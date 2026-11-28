"""Check GitHub Releases for newer versions and apply Windows updates.

The updater runs all network and file I/O on a background ``QThread``:

- ``fetch_latest_release`` queries the GitHub Releases API (``/releases/latest``, which skips
  drafts and pre-releases such as ``-rc.1``).
- ``is_newer`` compares SemVer tags (including ``-rc.N`` and ``.devN`` build suffixes).
- ``download_and_prepare`` downloads the Windows installer (when ``unins000.exe`` sits next to
  ``Lavenzure.exe``) or portable zip (otherwise), plus its ``.sha256`` checksum, and verifies the
  digest before touching anything.
- ``launch_updater`` writes a small detached ``.cmd`` script that waits for the current process to
  exit, runs the silent installer or copies the extracted zip over the app folder, and relaunches
  ``Lavenzure.exe``.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
import subprocess
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import requests
from PySide6.QtCore import QObject, Signal

import version

log = logging.getLogger(__name__)

DEFAULT_REPO = "ArrayPowerPlay/lavenzure-pet"
_SEMVER_RE = re.compile(
    r"^v?(?P<major>\d+)\.(?P<minor>\d+)\.(?P<patch>\d+)"
    r"(?:-(?P<pre>[0-9A-Za-z.-]+))?"
    r"(?:\.dev(?P<dev>\d+))?"
    r"(?:\+.*)?$"
)


class UpdateError(RuntimeError):
    """Raised when checking, downloading, or verifying an update fails."""


@dataclass(frozen=True)
class ReleaseInfo:
    """Metadata and Windows asset URLs for a GitHub Release."""

    version: str
    tag: str
    html_url: str
    installer_url: str | None = None
    installer_sha256_url: str | None = None
    zip_url: str | None = None
    zip_sha256_url: str | None = None


def _pre_key(pre: str) -> tuple[tuple[int, int | str], ...]:
    """Convert a pre-release string (e.g. ``rc.1``) into a SemVer-comparable tuple."""
    parts: list[tuple[int, int | str]] = []
    for item in pre.split("."):
        if item.isdigit():
            parts.append((0, int(item)))
        else:
            parts.append((1, item))
    return tuple(parts)


VersionKey = tuple[int, int, int, int, tuple[tuple[int, int | str], ...], int]


def parse_version(text: str) -> VersionKey | None:
    """Parse a version string into a comparable tuple, or ``None`` if not SemVer (e.g. ``dev``)."""
    match = _SEMVER_RE.match(text.strip())
    if not match:
        return None
    major = int(match["major"])
    minor = int(match["minor"])
    patch = int(match["patch"])
    pre = match["pre"]
    dev = match["dev"]
    if pre is None and dev is None:
        return (major, minor, patch, 1, (), 0)
    if pre is not None:
        return (major, minor, patch, 0, _pre_key(pre), int(dev) if dev is not None else 0)
    # ``0.4.1.dev3`` (commits after 0.4.0, before 0.4.1): sorts before 0.4.1 and after 0.4.0.
    return (major, minor, patch, 0, ((1, "dev"), (0, int(dev))), 0)


def is_newer(remote: str, current: str) -> bool:
    """Return ``True`` when ``remote`` is strictly newer than ``current``."""
    remote_key = parse_version(remote)
    current_key = parse_version(current)
    if remote_key is None or current_key is None:
        return False
    return remote_key > current_key


def install_mode(exe_path: Path | None = None) -> str:
    """Return ``"installer"``, ``"portable"``, or ``"source"`` for the running app."""
    if exe_path is None:
        if not getattr(sys, "frozen", False):
            return "source"
        exe_path = Path(sys.executable)
    app_dir = exe_path.parent
    if (app_dir / "unins000.exe").is_file():
        return "installer"
    return "portable"


def _find_asset(assets: list[dict], suffix: str, prefix: str = "") -> str | None:
    """Return the ``browser_download_url`` of the first matching release asset."""
    for asset in assets:
        name = str(asset.get("name", ""))
        if name.startswith(prefix) and name.endswith(suffix):
            url = asset.get("browser_download_url")
            if url:
                return str(url)
    return None


def fetch_latest_release(repo: str = DEFAULT_REPO, timeout: float = 10.0) -> ReleaseInfo | None:
    """Fetch the latest stable GitHub Release for ``repo`` (``None`` if none exists)."""
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"Lavenzure/{version.get_version()}",
    }
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
    except requests.RequestException as exc:
        raise UpdateError(f"Network error: {exc}") from exc
    if response.status_code == 404:
        return None
    if not response.ok:
        raise UpdateError(f"GitHub API returned HTTP {response.status_code}")

    data = response.json()
    tag = str(data.get("tag_name", "")).strip()
    if not tag or parse_version(tag) is None:
        return None
    assets = data.get("assets") or []
    return ReleaseInfo(
        version=tag.lstrip("v"),
        tag=tag,
        html_url=str(data.get("html_url") or f"https://github.com/{repo}/releases/tag/{tag}"),
        installer_url=_find_asset(assets, "-win-x64.exe", prefix="Lavenzure-Setup-"),
        installer_sha256_url=_find_asset(assets, "-win-x64.exe.sha256", prefix="Lavenzure-Setup-"),
        zip_url=_find_asset(assets, "-win-x64.zip", prefix="Lavenzure-"),
        zip_sha256_url=_find_asset(assets, "-win-x64.zip.sha256", prefix="Lavenzure-"),
    )


def download_file(
    url: str,
    dest: Path,
    on_progress: Callable[[int, int], None] | None = None,
    timeout: float = 30.0,
) -> Path:
    """Download ``url`` to ``dest``, reporting ``(bytes_read, total_bytes)`` if available."""
    headers = {"User-Agent": f"Lavenzure/{version.get_version()}"}
    try:
        with requests.get(url, headers=headers, stream=True, timeout=timeout) as response:
            response.raise_for_status()
            total = int(response.headers.get("Content-Length") or 0)
            read = 0
            with dest.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=65536):
                    if chunk:
                        handle.write(chunk)
                        read += len(chunk)
                        if on_progress is not None:
                            on_progress(read, total)
    except requests.RequestException as exc:
        raise UpdateError(f"Download failed: {exc}") from exc
    return dest


def verify_sha256(file_path: Path, sha256_text: str) -> bool:
    """Return ``True`` if ``file_path`` matches the hex digest at the start of ``sha256_text``."""
    parts = sha256_text.strip().split()
    if not parts:
        return False
    expected = parts[0].lower()
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest().lower() == expected


def download_and_prepare(
    release: ReleaseInfo,
    mode: str | None = None,
    on_progress: Callable[[int, int], None] | None = None,
) -> tuple[str, Path]:
    """Download and verify the appropriate Windows package for ``mode``.

    Returns ``(chosen_mode, downloaded_file_path)``.
    """
    chosen = mode or install_mode()
    if chosen == "installer" and release.installer_url:
        pkg_url = release.installer_url
        sha_url = release.installer_sha256_url
        filename = pkg_url.rsplit("/", 1)[-1]
    elif release.zip_url:
        chosen = "portable"
        pkg_url = release.zip_url
        sha_url = release.zip_sha256_url
        filename = pkg_url.rsplit("/", 1)[-1]
    elif release.installer_url:
        chosen = "installer"
        pkg_url = release.installer_url
        sha_url = release.installer_sha256_url
        filename = pkg_url.rsplit("/", 1)[-1]
    else:
        raise UpdateError("No Windows update package found in this release.")

    work_dir = Path(tempfile.mkdtemp(prefix="lavenzure-update-"))
    pkg_path = work_dir / filename
    download_file(pkg_url, pkg_path, on_progress=on_progress)

    if sha_url:
        sha_path = work_dir / f"{filename}.sha256"
        download_file(sha_url, sha_path)
        if not verify_sha256(pkg_path, sha_path.read_text(encoding="ascii", errors="replace")):
            raise UpdateError("Downloaded file failed SHA-256 verification.")

    return chosen, pkg_path


def build_update_script(
    mode: str,
    package_path: Path,
    app_dir: Path,
    pid: int,
    exe_name: str = "Lavenzure.exe",
) -> str:
    """Return the Windows ``.cmd`` script text that waits for ``pid``, updates, and relaunches."""
    target_exe = app_dir / exe_name
    work_dir = package_path.parent
    lines = [
        "@echo off",
        "setlocal",
        f'powershell -NoProfile -Command '
        f'"Wait-Process -Id {pid} -Timeout 30 -ErrorAction SilentlyContinue"',
    ]
    if mode == "installer":
        lines.append(f'"{package_path}" /SILENT /NORESTART /CLOSEAPPLICATIONS')
    else:
        extract_dir = work_dir / "extracted"
        lines.append(
            f'powershell -NoProfile -Command "Expand-Archive -LiteralPath \'{package_path}\' '
            f'-DestinationPath \'{extract_dir}\' -Force"'
        )
        lines.append(f'xcopy "{extract_dir}\\Lavenzure\\*" "{app_dir}\\" /E /Y /I /Q')
    lines.append(f'start "" "{target_exe}"')
    lines.append(f'rmdir /S /Q "{work_dir}" 2>nul')
    return "\r\n".join(lines) + "\r\n"


def launch_updater(
    mode: str,
    package_path: Path,
    app_dir: Path | None = None,
    pid: int | None = None,
) -> Path:
    """Write and start the detached Windows update script; returns the script path."""
    target_dir = app_dir or Path(sys.executable).parent
    current_pid = pid if pid is not None else os.getpid()
    script_path = package_path.parent / "apply_update.cmd"
    script_path.write_text(
        build_update_script(mode, package_path, target_dir, current_pid),
        encoding="utf-8",
    )
    flags = (
        getattr(subprocess, "DETACHED_PROCESS", 0)
        | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        | getattr(subprocess, "CREATE_NO_WINDOW", 0)
    )
    subprocess.Popen(
        ["cmd.exe", "/c", str(script_path)],
        creationflags=flags,
        close_fds=True,
    )
    return script_path


class UpdateCheckWorker(QObject):
    """Checks GitHub Releases for a newer version on a worker thread."""

    finished = Signal(object, bool)  # (ReleaseInfo | None, is_newer)
    failed = Signal(str)

    def __init__(self, current_version: str, repo: str = DEFAULT_REPO) -> None:
        """Store the running version and GitHub repo slug."""
        super().__init__()
        self._current = current_version
        self._repo = repo

    def run(self) -> None:
        """Query GitHub and emit ``finished`` or ``failed``."""
        try:
            release = fetch_latest_release(self._repo)
            newer = release is not None and is_newer(release.version, self._current)
            self.finished.emit(release, newer)
        except Exception as exc:  # noqa: BLE001
            log.warning("Update check failed: %s", exc)
            self.failed.emit(str(exc))


class UpdateDownloadWorker(QObject):
    """Downloads and verifies the update package on a worker thread."""

    progress = Signal(int)  # 0..100, or -1 when total size is unknown
    finished = Signal(str, object)  # (mode, Path)
    failed = Signal(str)

    def __init__(self, release: ReleaseInfo, mode: str | None = None) -> None:
        """Store the target release and optional install mode."""
        super().__init__()
        self._release = release
        self._mode = mode

    def run(self) -> None:
        """Download + verify the update package and emit ``finished`` or ``failed``."""
        last_pct = -2

        def on_progress(read: int, total: int) -> None:
            nonlocal last_pct
            pct = int(read * 100 / total) if total > 0 else -1
            if pct != last_pct:
                last_pct = pct
                self.progress.emit(pct)

        try:
            chosen_mode, pkg_path = download_and_prepare(
                self._release, mode=self._mode, on_progress=on_progress
            )
            self.finished.emit(chosen_mode, pkg_path)
        except Exception as exc:  # noqa: BLE001
            log.exception("Update download failed")
            self.failed.emit(str(exc))
