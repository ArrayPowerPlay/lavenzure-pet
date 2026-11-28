"""Entry point: wires the overlay sprite, chat bubble, agent, and background monitors together.

Components never reference each other directly; ``LavenzureApp._wire_signals`` connects their Qt
signals. Startup order: logging -> single-instance check -> build components -> show the pet.
"""
from __future__ import annotations

import os

# numpy's OpenBLAS starts one worker thread per CPU core and reserves ~30 MB for each of them
# (~500 MB on a 16-thread CPU) as soon as numpy is imported. The pet only does tiny array maths,
# so one thread is plenty. This must run before anything imports numpy.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import logging
import random
import sys
from datetime import datetime
from typing import Any

from PySide6.QtCore import QObject, Qt, QThread, QTimer, QUrl, Signal, Slot
from PySide6.QtGui import QCursor, QDesktopServices
from PySide6.QtWidgets import QApplication, QSystemTrayIcon

import app_logging
import config
import updater
import version
from agent.emotion import split_emotion, split_emotion_partial
from agent.errors import friendly_error
from agent.graph import PROVIDERS, reset_agent, run_agent, set_provider
from agent.memory import SessionMemory
from autostart import startup
from chat.attachments import ChatAttachment, build_user_content
from chat.chat_bubble import ChatBubble
from monitor.background_monitor import BackgroundMonitor
from monitor.user_activity import UserActivityWatcher
from overlay.behavior import GREET_SECONDS, BehaviorController, PetState
from overlay.character import OUTFITS, Mood
from overlay.overlay_window import OverlaySprite
from overlay.speech_bubble import SpeechBubble
from paths import resource
from pet_lines import PetLines
from single_instance import SingleInstance
from ui.menus import PetMenu, themed_menu
from ui.settings_window import FPS_CHOICES, SettingsWindow
from ui.tray_icon import make_tray_icon
from user_settings import UserSettings

log = logging.getLogger(__name__)

DATA_DIR = resource("data")

# Emotion tag of an AI reply -> face the pet shows while the reply appears (decision E1).
EMOTION_MOODS = {"happy": Mood.HAPPY, "scared": Mood.SCARED, "angry": Mood.ANGRY,
                 "chill": Mood.CHILL, "surprised": Mood.SURPRISED, "thinking": Mood.THINKING,
                 "yuck": Mood.YUCK, "cool": Mood.COOL}
EMOTION_SECONDS = 5.0
WELCOME_DELAY_MS = 1000   # greet after the wake-up stretch (``Mood.WAKE``, 0.9 s) has played
GREETING_EXTRA_MS = 1500  # the festive greeting bubble stays this much longer than a plain line
GREETING_LIFT_R = 0.7     # the greeting card sits this much higher (in R) to clear the flame tips


def reading_ms(text: str) -> int:
    """How long a self-hiding bubble stays up: long enough to read ``text`` (4-9 seconds)."""
    return max(4000, min(9000, 1500 + 60 * len(text)))


class AgentWorker(QObject):
    """Runs the (potentially slow) LangGraph agent call off the Qt UI thread."""

    partial = Signal(str)   # the reply so far while it streams in (with its emotion tag)
    finished = Signal(str)  # the reply text (still starting with its emotion tag)
    failed = Signal(str)    # a friendly, in-character explanation (in the Settings language)

    def __init__(
        self,
        history: list[dict],
        message: str | list[dict[str, Any]],
        language: str = "en",
    ) -> None:
        """Store the conversation so far, the new user message and the language (Settings) in
        which a failure is explained, for ``run``."""
        super().__init__()
        self._history = history
        self._message = message
        self._language = language

    def run(self) -> None:
        """Call the agent (in the worker thread) and emit ``finished`` or ``failed``."""
        try:
            reply = run_agent(self._history, self._message, on_text=self.partial.emit)
            self.finished.emit(reply)
        except Exception as exc:  # noqa: BLE001 - surface any failure to the chat UI
            log.exception("Agent call failed")
            self.failed.emit(friendly_error(exc, self._language))


class LavenzureApp(QObject):
    """Builds every component, connects them with signals and runs the Qt event loop.

    It is a ``QObject`` living in the UI thread on purpose, and the handlers of the agent's
    worker signals are real ``@Slot`` methods: only then does Qt queue those signals and run the
    handlers in the UI thread. (Connected to a plain Python callable, PySide calls it directly in
    the worker thread, where touching widgets is not allowed.)
    """

    def __init__(self, app: QApplication, instance: SingleInstance) -> None:
        """Create the pet, bubble, chat, monitor and tray; show the pet."""
        super().__init__()
        self.app = app
        self.instance = instance

        self.sprite = OverlaySprite()
        self.bubble = SpeechBubble(self.sprite.bubble_anchor)
        self.behavior = BehaviorController(self.sprite)
        self.chat = ChatBubble(self.sprite.body_rect)
        self.monitor = BackgroundMonitor()
        self.activity = UserActivityWatcher()
        self.pet_menu = PetMenu()
        self.settings: SettingsWindow | None = None
        # Performance modes chosen in the Settings window (remembered between runs).
        self.user_settings = UserSettings()
        # A rate saved by an older version (e.g. 45) snaps to the nearest one still offered.
        saved_fps = int(self.user_settings.get("max_fps"))
        self.sprite.set_max_fps(min(FPS_CHOICES, key=lambda choice: abs(choice - saved_fps)))
        self.sprite.character.set_lite_flame(bool(config.get("performance.lite_flame", True)))
        # What the pet wears (Settings > Outfit; Xmas = scarf, snowy log, greetings).
        saved_outfit = str(self.user_settings.get("outfit"))
        self.sprite.character.set_outfit(saved_outfit if saved_outfit in OUTFITS else "normal")
        self.memory = SessionMemory(
            ttl_seconds=config.get("memory.idle_timeout_minutes", 15) * 60
        )
        # Wipe the whole conversation (screen + memory) once it has been idle past the TTL.
        self._memory_timer = QTimer()
        self._memory_timer.timeout.connect(self._expire_chat_history)
        self._memory_timer.start(20_000)

        # Everything the pet says, in the language chosen in Settings (alerts too).
        self.lines = PetLines(DATA_DIR)
        self._apply_language(str(self.user_settings.get("language")))
        # Which AI answers the chat (Gemini / OpenAI), chosen in Settings.
        saved_provider = str(self.user_settings.get("provider"))
        set_provider(saved_provider if saved_provider in PROVIDERS else "gemini")

        self._alert_message = ""
        self._reminder_texts: list[str] = []   # reminders on screen until the pet is clicked
        self._reply_emotion_shown = False   # the streaming reply already played its face
        self._agent_thread: QThread | None = None
        self._agent_worker: AgentWorker | None = None
        self._available_update: updater.ReleaseInfo | None = None
        self._update_check_thread: QThread | None = None
        self._update_check_worker: updater.UpdateCheckWorker | None = None
        self._update_dl_thread: QThread | None = None
        self._update_dl_worker: updater.UpdateDownloadWorker | None = None
        self._update_silent = True
        self._update_state: tuple[str, str] = ("idle", "")
        # "Welcome back" (T1) waits for the wake-up stretch to finish; restartable single shot.
        self._welcome_timer = QTimer(self)
        self._welcome_timer.setSingleShot(True)
        self._away_seconds = 0.0

        self._wire_signals()
        self._build_tray_icon()
        self.activity.check()   # apply night / dozing right away instead of after a second

        if config.get("updates.check_on_startup", True):
            delay_ms = int(float(config.get("updates.startup_delay_seconds", 5)) * 1000)
            self._startup_update_timer = QTimer(self)
            self._startup_update_timer.setSingleShot(True)
            self._startup_update_timer.timeout.connect(lambda: self._check_for_updates(silent=True))
            self._startup_update_timer.start(delay_ms)

        self.sprite.show()

    def _wire_signals(self) -> None:
        """Connect component signals to the app's handlers (the only place components meet)."""
        self.instance.activated.connect(self._open_chat)
        self.sprite.clicked.connect(self._on_pet_clicked)
        self.sprite.right_clicked.connect(self._show_pet_menu)
        self.pet_menu.chat_requested.connect(self._open_chat)
        self.pet_menu.rest_requested.connect(self._set_resting)
        self.pet_menu.hide_requested.connect(self._hide_pet)
        self.behavior.speak_requested.connect(self._say_random_line)
        self.behavior.greet_requested.connect(self._say_greeting)
        self.chat.message_sent.connect(self._on_chat_message)
        self.chat.closed.connect(lambda: self.behavior.set_chatting(False))

        self.activity.dozing_changed.connect(self.behavior.set_dozing)
        self.activity.night_changed.connect(self.behavior.set_night)
        self.activity.user_returned.connect(self._on_user_returned)
        self._welcome_timer.timeout.connect(self._greet_return)

        self.monitor.alert_triggered.connect(self._on_alert)
        self.monitor.ambient_due.connect(self._on_ambient_due)
        self.monitor.reminder_triggered.connect(self._on_reminder)
        # The bubble's Reminders tab mirrors the monitor's list and asks it to cancel ones.
        self.monitor.reminders_changed.connect(self.chat.set_reminders)
        self.monitor.reminders_dismissed.connect(self._dismiss_reminders)
        self.chat.reminder_cancel_requested.connect(self.monitor.remove_reminder)
        # Notes written by the app (not the AI) whenever the AI really set / cancelled one.
        self.monitor.reminder_added.connect(
            lambda r: self._note_reminder("reminder_set_note", r))
        self.monitor.reminder_cancelled.connect(
            lambda r: self._note_reminder("reminder_cancelled_note", r))
        self.chat.set_reminders(self.monitor.pending_reminders())

    def _build_tray_icon(self) -> None:
        """Create the system-tray icon (a portrait drawn by the character itself) and its menu:
        Settings, Quit App, plus ``Show Pet`` while the pet is hidden (hiding it is done from the
        pet's right-click menu, so the tray has no ``Hide Pet``)."""
        self.tray = QSystemTrayIcon(make_tray_icon(), self.app)
        self.tray.setToolTip(version.display_name())

        self._tray_menu = themed_menu()
        self.show_action = self._tray_menu.addAction("Show Pet")
        self.show_action.triggered.connect(self._show_pet)
        self.show_action.setVisible(False)
        self._tray_menu.addAction("Settings", self._open_settings)
        self.update_action = self._tray_menu.addAction("Check for updates", self._on_tray_update)
        self._tray_menu.addSeparator()
        self._tray_menu.addAction("Quit App", self.app.quit)

        self.tray.setContextMenu(self._tray_menu)
        self.tray.show()

    def _open_settings(self) -> None:
        """Open the Settings window (built on first use and wired to the pet)."""
        if self.settings is None:
            self.settings = SettingsWindow(max_fps=self.sprite.max_fps,
                                           language=self.lines.language,
                                           provider=str(self.user_settings.get("provider")),
                                           outfit=self.sprite.character.outfit,
                                           autostart=startup.is_enabled())
            self.settings.max_fps_changed.connect(self._set_max_fps)
            self.settings.language_changed.connect(self._set_language)
            self.settings.outfit_changed.connect(self._set_outfit)
            self.settings.provider_changed.connect(self._set_provider)
            self.settings.autostart_toggled.connect(self._set_autostart)
            self.settings.api_keys_changed.connect(reset_agent)
            self.settings.update_check_requested.connect(
                lambda: self._check_for_updates(silent=False)
            )
            self.settings.update_install_requested.connect(self._install_update)
            self.sprite.frame_rate_changed.connect(self.settings.show_frame_rate)
        self.settings.set_update_state(*self._update_state)
        self.settings.open()

    def _set_max_fps(self, fps: int) -> None:
        """Settings: change the frame rate and remember the choice."""
        self.sprite.set_max_fps(fps)
        self.user_settings.set("max_fps", fps)
        log.info("Frame rate %d fps", fps)

    def _apply_language(self, language: str) -> None:
        """Use ``language`` for every line the pet says from now on (pools and alerts)."""
        self.lines.set_language(language)
        self.monitor.set_language(self.lines.language)
        self.chat.set_language(self.lines.language)

    def _set_provider(self, provider: str) -> None:
        """Settings: switch the chat AI (Gemini / OpenAI) and remember the choice."""
        set_provider(provider)
        self.user_settings.set("provider", provider)
        log.info("Chat AI %s", provider)

    def _set_autostart(self, enabled: bool) -> None:
        """Settings: turn "Start with Windows" on or off; the switch then shows what really
        happened (it goes back off if Windows refused)."""
        try:
            startup.enable() if enabled else startup.disable()
        except OSError:
            log.exception("Could not change the Start with Windows setting")
        if self.settings is not None:
            self.settings.set_autostart(startup.is_enabled())
        log.info("Start with Windows: %s", startup.is_enabled())

    def _set_outfit(self, outfit: str) -> None:
        """Settings: dress the pet (``normal`` / ``xmas``; the scarf fades in or out with a
        little poof) and remember the choice."""
        self.sprite.character.set_outfit(outfit)
        self.user_settings.set("outfit", outfit)
        log.info("Outfit %s", outfit)

    def _set_language(self, language: str) -> None:
        """Settings: switch the pet's language and remember the choice."""
        self._apply_language(language)
        self.user_settings.set("language", self.lines.language)
        log.info("Language %s", self.lines.language)

    # ------------------------------------------------------------------ bubble / pet reactions

    def _say(self, text: str, auto_hide_ms: int | None) -> None:
        """Show ``text`` in the speech bubble, or as a tray notification while the pet is hidden."""
        if self.sprite.isVisible():
            self.bubble.show_text(text, auto_hide_ms)
        else:
            self.tray.showMessage("Lavenzure", text, QSystemTrayIcon.MessageIcon.NoIcon,
                                  auto_hide_ms or 10_000)

    def _on_pet_clicked(self) -> None:
        """A click dismisses whatever is waiting on screen (reminders and / or an alert; the
        alarm clock is put away with a smiling "okay!" blink); otherwise the pet plays a random
        reaction."""
        self.monitor.notify_activity()
        alert = self.behavior.state == PetState.ALERT
        if self._reminder_texts or self.behavior.reminding or alert:
            if alert:
                self._dismiss_alert()
            self._clear_reminders()
            return
        self.behavior.play_random_reaction()

    def _clear_reminders(self) -> None:
        """Take the due reminders off the screen: the bubble text goes, the clock is put away."""
        self._reminder_texts.clear()
        self.behavior.clear_reminder()
        self._show_sticky()

    def _note_reminder(self, key: str, reminder) -> None:
        """Add the app's own note about a reminder (``key`` = set / cancelled) to the chat."""
        now = datetime.now()
        when = self.lines.when(datetime.fromtimestamp(reminder.due), now)
        self.chat.append_note(self.lines.phrase(key, when=when, message=reminder.message))

    def _dismiss_reminders(self) -> None:
        """The AI was asked to turn off the reminders showing on the pet: same as a click, but
        an alert (if any) stays."""
        if self._reminder_texts or self.behavior.reminding:
            self._clear_reminders()

    def _dismiss_alert(self) -> None:
        """The user acknowledged the alert: calm face, the alert text gone, and the monitor stays
        quiet for ``system_status.snooze_minutes`` before alerting again."""
        self.behavior.clear_alert()
        self.monitor.clear_alert()
        self._alert_message = ""
        self._show_sticky()

    def _show_sticky(self) -> None:
        """Show the reminders and the alert still waiting in one bubble that stays until the pet
        is clicked, or hide the bubble when nothing is waiting any more."""
        parts = [*self._reminder_texts, *([self._alert_message] if self._alert_message else [])]
        if parts:
            self._say("\n\n".join(parts), auto_hide_ms=None)
        else:
            self.bubble.hide()

    def _set_resting(self, active: bool) -> None:
        """Right-click menu ``Idle`` / ``Wander``. Choosing ``Idle`` during an alert also
        dismisses the alert, so the pet goes straight to sleep."""
        self.behavior.set_resting(active)
        if active and self.behavior.state == PetState.ALERT:
            self._dismiss_alert()

    def _say_random_line(self) -> None:
        """The "speak" reaction: one random line from the care + fact/joke pools (70 lines)."""
        if not self.bubble.is_sticky():
            text = self.lines.random_line(datetime.now())
            self._say(text, auto_hide_ms=reading_ms(text))
            self.monitor.notify_activity()

    def _say_greeting(self) -> None:
        """Show the festive greeting of the occasion the pet is dressed for (Xmas outfit ->
        "Merry Christmas!") in the big greeting bubble; nothing without an occasion or while a
        sticky bubble (alert, reminder) is up."""
        occasion = self.sprite.character.occasion
        if occasion is None or self.bubble.is_sticky():
            return
        emoji, title, line = self.lines.greeting(occasion)
        lift = round(GREETING_LIFT_R * self.sprite.character.R)
        self.bubble.show_greeting(emoji, title, line,
                                  auto_hide_ms=reading_ms(title + line) + GREETING_EXTRA_MS,
                                  lift=lift)
        self.monitor.notify_activity()

    def _show_pet_menu(self) -> None:
        """Right-click on the pet: the small Chat / Idle (Wander) / Hide Pet menu at the cursor."""
        self.monitor.notify_activity()
        self.pet_menu.popup(QCursor.pos(), self.behavior.resting)

    def _on_alert(self, message: str) -> None:
        """System-status alert: alert face + a bubble that stays until the pet is clicked."""
        self._alert_message = message
        self.behavior.trigger_alert()
        self._show_sticky()

    def _on_ambient_due(self) -> None:
        """Time for a line of its own (care line and fact/joke take turns; with an occasion's
        outfit on, sometimes the festive greeting instead). Skipped while the pet is hidden or
        asleep, the chat is open, or a sticky bubble (alert, reminder) is up."""
        if (not self.sprite.isVisible() or self.behavior.sleeping or self.chat.isVisible()
                or self.bubble.is_sticky()):
            return
        character = self.sprite.character
        if (character.occasion is not None
                and random.random() < float(config.get("ambient.greeting_share", 0.3))):
            character.play(Mood.CHEER, GREET_SECONDS)   # now and then the festive greeting
            self._say_greeting()
            return
        text = self.lines.next_ambient(datetime.now())
        self.sprite.character.play(Mood.HAPPY, 1.6)
        self.sprite.character.talk(min(3.0, 0.05 * len(text)))
        self.bubble.show_text(text, auto_hide_ms=reading_ms(text))

    def _on_user_returned(self, seconds: float) -> None:
        """The user came back after the pet dozed off: greet them once the pet has woken up."""
        self._away_seconds = seconds
        self._welcome_timer.start(WELCOME_DELAY_MS)

    def _greet_return(self) -> None:
        """Say "Welcome back! You were away 25 minutes." with a happy face (task T1). Skipped
        while the pet is hidden or still asleep (``Idle`` chosen), the chat is open, or a
        sticky bubble (reminder, alert) is waiting - those matter more than a greeting."""
        if (not self.sprite.isVisible() or self.behavior.sleeping or self.chat.isVisible()
                or self.bubble.is_sticky() or self.behavior.reminding
                or self.behavior.state == PetState.ALERT):
            return
        text = self.lines.welcome_back(self._away_seconds)
        self.sprite.character.play(Mood.HAPPY, 1.6)
        self.sprite.character.talk(min(3.0, 0.05 * len(text)))
        self.bubble.show_text(text, auto_hide_ms=reading_ms(text))
        log.info("Welcome back after %.0f s away", self._away_seconds)

    def _on_reminder(self, message: str, line: str, minutes_late: int) -> None:
        """A reminder is due: the pet comes out if hidden (wakes up if asleep), stops, shows the
        ``remind`` face with the alarm clock ringing beside it, and says its own line (written
        by the AI when the reminder was set) in a bubble. Bubble and clock stay until the pet is
        clicked (together with any other reminder or alert still waiting). Only a reminder saved
        before round 28 has no line; it falls back to "Reminder: <task>"."""
        if line and minutes_late > 0:
            text = self.lines.phrase("reminder_line_late", line=line, minutes=minutes_late)
        elif line:
            text = line
        elif minutes_late > 0:
            text = self.lines.phrase("reminder_late", message=message, minutes=minutes_late)
        else:
            text = self.lines.phrase("reminder", message=message)
        self._reminder_texts.append(text)
        if not self.sprite.isVisible():
            self._toggle_visibility()
        self.behavior.trigger_reminder()
        self._show_sticky()

    def _toggle_visibility(self) -> None:
        """Hide or show the pet (the agent and the monitor keep running)."""
        if self.sprite.isVisible():
            self.sprite.hide()
            self.bubble.hide()
            self.chat.hide()
            self.show_action.setVisible(True)
        else:
            self.sprite.show()
            self.show_action.setVisible(False)
            if self._reminder_texts or self._alert_message:
                self._show_sticky()        # bring back what is still waiting for a click

    def _show_pet(self) -> None:
        """Tray menu ``Show Pet`` (only offered while the pet is hidden): bring it back."""
        if not self.sprite.isVisible():
            self._toggle_visibility()

    def _hide_pet(self) -> None:
        """Right-click menu ``Hide Pet``: hide it (the tray icon's ``Show Pet`` brings it back)."""
        if self.sprite.isVisible():
            self._toggle_visibility()

    # ------------------------------------------------------------------ chat

    def _open_chat(self) -> None:
        """Open the chat bubble beside the pet; the pet stands still while it is open."""
        if not self.sprite.isVisible():
            self._toggle_visibility()
        self.behavior.set_chatting(True)
        self.chat.open()

    def _expire_chat_history(self) -> None:
        """After the idle TTL the conversation is gone for good, on screen and in memory."""
        if self.memory.check_and_clear_if_idle():
            self.chat.clear_history()

    def _on_chat_message(
        self,
        message: str,
        attachments: list[ChatAttachment] | None = None,
    ) -> None:
        """Run the agent for ``message`` (plus any attachments) on a fresh worker thread."""
        self.monitor.notify_activity()
        payload = build_user_content(message, attachments or (), language=self.lines.language)
        history = self.memory.get_history()
        self.memory.add("user", payload)
        self.chat.set_thinking(True)
        self.sprite.character.set_thinking(True)

        self._reply_emotion_shown = False
        self._agent_thread = QThread()
        self._agent_worker = AgentWorker(history, payload, self.lines.language)
        self._agent_worker.moveToThread(self._agent_thread)
        self._agent_thread.started.connect(self._agent_worker.run)
        # Explicitly queued: the handlers touch widgets, so they must run in the UI thread.
        queued = Qt.ConnectionType.QueuedConnection
        self._agent_worker.partial.connect(self._on_agent_partial, queued)
        self._agent_worker.finished.connect(self._on_agent_reply, queued)
        self._agent_worker.failed.connect(self._on_agent_error, queued)
        self._agent_worker.finished.connect(self._agent_thread.quit)
        self._agent_worker.failed.connect(self._agent_thread.quit)
        self._agent_thread.start()

    def _show_reply_emotion(self, emotion: str | None) -> None:
        """Play the reply's emotion on the pet's face for a few seconds (once per reply)."""
        if self._reply_emotion_shown:
            return
        self._reply_emotion_shown = True
        character = self.sprite.character
        character.set_thinking(False)
        mood = EMOTION_MOODS.get(emotion or "")
        if mood is not None:
            character.play(mood, EMOTION_SECONDS)

    @Slot(str)
    def _on_agent_partial(self, partial: str) -> None:
        """A piece of the reply arrived: show the text so far, the face as soon as the emotion tag
        is known, and keep the mouth moving while words come in."""
        emotion, text, settled = split_emotion_partial(partial)
        if not settled:
            return
        self._show_reply_emotion(emotion)
        if text:
            self.chat.stream_message(text)
            self.sprite.character.talk(0.6)

    @Slot(str)
    def _on_agent_reply(self, reply: str) -> None:
        """Show the final reply (without its emotion tag) in the chat bubble, show the emotion on
        the pet's face if streaming hasn't already, and move its mouth."""
        emotion, text = split_emotion(reply)
        self.memory.add("assistant", reply)   # keep the tag: the model sees its own format
        streamed = self._reply_emotion_shown
        self.chat.finish_stream(text)
        self.chat.set_thinking(False)
        self._show_reply_emotion(emotion)
        # Move the mouth a little longer; without streaming, for about as long as saying it takes.
        self.sprite.character.talk(1.0 if streamed else min(5.0, max(1.2, len(text) * 0.045)))

    @Slot(str)
    def _on_agent_error(self, message: str) -> None:
        """Show the friendly error message (details are already in the log file); text that
        already streamed in stays above it."""
        self.chat.finish_stream(None)
        self.chat.append_message("Lavenzure", message)
        self.chat.set_thinking(False)
        self.sprite.character.set_thinking(False)

    def run(self) -> int:
        """Run the Qt event loop until the user quits; returns the exit code."""
        return self.app.exec()

    # ------------------------------------------------------------------ updates

    def _set_update_state(self, state: str, detail: str = "") -> None:
        """Remember the update UI state and push it to Settings if open."""
        self._update_state = (state, detail)
        if self.settings is not None:
            self.settings.set_update_state(state, detail)

    def _on_tray_update(self) -> None:
        """Tray action: install a known update, or check for one now."""
        if self._available_update is not None:
            self._install_update()
        else:
            self._check_for_updates(silent=False)

    def _check_for_updates(self, silent: bool = False) -> None:
        """Query GitHub Releases in a background thread for a newer version."""
        if self._update_check_thread is not None and self._update_check_thread.isRunning():
            return
        if self._update_dl_thread is not None and self._update_dl_thread.isRunning():
            return
        self._update_silent = silent
        if not silent:
            self._set_update_state("checking")

        repo = str(config.get("updates.repo", updater.DEFAULT_REPO))
        self._update_check_thread = QThread()
        self._update_check_worker = updater.UpdateCheckWorker(version.get_version(), repo=repo)
        self._update_check_worker.moveToThread(self._update_check_thread)
        self._update_check_thread.started.connect(self._update_check_worker.run)
        queued = Qt.ConnectionType.QueuedConnection
        self._update_check_worker.finished.connect(self._on_update_checked, queued)
        self._update_check_worker.failed.connect(self._on_update_check_failed, queued)
        self._update_check_worker.finished.connect(self._update_check_thread.quit)
        self._update_check_worker.failed.connect(self._update_check_thread.quit)
        self._update_check_thread.start()

    @Slot(object, bool)
    def _on_update_checked(self, release: object, newer: bool) -> None:
        """Handle the GitHub release check result on the UI thread."""
        if isinstance(release, updater.ReleaseInfo) and newer:
            self._available_update = release
            self.update_action.setText(f"Update to v{release.version}")
            self._set_update_state("available", release.version)
            if self._update_silent and self.behavior.state not in (
                PetState.ALERT, PetState.SLEEP, PetState.DOZE
            ) and not self._reminder_texts:
                self._say(self.lines.phrase("update_available", version=release.version), 8000)
            return

        self._available_update = None
        self.update_action.setText("Check for updates")
        if not self._update_silent:
            self._set_update_state("idle", "You are on the latest version.")

    @Slot(str)
    def _on_update_check_failed(self, error: str) -> None:
        """Surface a manual update-check failure; startup checks stay quiet."""
        if not self._update_silent:
            self._set_update_state("error", error)

    def _install_update(self) -> None:
        """Download and apply the available update (or open GitHub when running from source)."""
        release = self._available_update
        if release is None:
            return
        if updater.install_mode() == "source":
            QDesktopServices.openUrl(QUrl(release.html_url))
            return
        if self._update_dl_thread is not None and self._update_dl_thread.isRunning():
            return

        self._set_update_state("downloading", "0%")
        self.update_action.setEnabled(False)
        self._update_dl_thread = QThread()
        self._update_dl_worker = updater.UpdateDownloadWorker(release)
        self._update_dl_worker.moveToThread(self._update_dl_thread)
        self._update_dl_thread.started.connect(self._update_dl_worker.run)
        queued = Qt.ConnectionType.QueuedConnection
        self._update_dl_worker.progress.connect(self._on_update_progress, queued)
        self._update_dl_worker.finished.connect(self._on_update_downloaded, queued)
        self._update_dl_worker.failed.connect(self._on_update_download_failed, queued)
        self._update_dl_worker.finished.connect(self._update_dl_thread.quit)
        self._update_dl_worker.failed.connect(self._update_dl_thread.quit)
        self._update_dl_thread.start()

    @Slot(int)
    def _on_update_progress(self, pct: int) -> None:
        """Show download percentage in Settings and tray tooltip."""
        detail = f"{pct}%" if pct >= 0 else ""
        self._set_update_state("downloading", detail)
        self.tray.setToolTip(
            f"{version.display_name()} (downloading update {detail})".strip()
        )

    @Slot(str, object)
    def _on_update_downloaded(self, mode: str, pkg_path: object) -> None:
        """Launch the detached update script and exit so files can be replaced."""
        from pathlib import Path

        self.tray.setToolTip(version.display_name())
        if isinstance(pkg_path, Path):
            updater.launch_updater(mode, pkg_path)
            self.app.quit()

    @Slot(str)
    def _on_update_download_failed(self, error: str) -> None:
        """Re-enable the update action and show the download/checksum error."""
        self.tray.setToolTip(version.display_name())
        self.update_action.setEnabled(True)
        self._set_update_state("error", error)


def main() -> int:
    """Start logging, make sure only one pet runs, then run the app."""
    log_file = app_logging.setup_logging()
    log.info("Lavenzure starting (log file: %s)", log_file)
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    instance = SingleInstance()
    if not instance.acquire():
        return 0  # the running pet was asked to open its chat window instead
    code = LavenzureApp(app, instance).run()
    log.info("Lavenzure exiting (code %s)", code)
    return code


if __name__ == "__main__":
    sys.exit(main())
