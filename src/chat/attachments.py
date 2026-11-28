"""Chat attachments: image paste, file loading, size/type validation and LLM block building.

Supported inputs:

- Images (``png``, ``jpg``, ``jpeg``, ``webp``, ``gif``, ``bmp``; ``bmp`` is converted to PNG so
  both Gemini and OpenAI accept it) — pasted from the clipboard or chosen in a file dialog.
- PDF files (``pdf``) — sent as base64 ``file`` blocks supported by both LangChain providers.
- Plain text and source code files (``.txt``, ``.md``, ``.csv``, ``.json``, ``.py``, ...) —
  decoded safely and included as labelled text blocks.
"""
from __future__ import annotations

import base64
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

from PySide6.QtCore import QBuffer, QIODevice, QMimeData, Qt
from PySide6.QtGui import QColor, QImage

import config

AttachmentKind = Literal["image", "pdf", "text"]

DEFAULT_MAX_ATTACHMENTS = 5
DEFAULT_MAX_ATTACHMENT_MB = 10

IMAGE_EXTENSIONS: dict[str, str] = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".bmp": "image/bmp",
}
PDF_EXTENSIONS: dict[str, str] = {".pdf": "application/pdf"}
TEXT_EXTENSIONS: frozenset[str] = frozenset({
    ".txt", ".md", ".markdown", ".csv", ".tsv", ".json", ".jsonl",
    ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf", ".env", ".log",
    ".py", ".js", ".jsx", ".ts", ".tsx", ".html", ".htm", ".css",
    ".xml", ".sql", ".sh", ".bat", ".ps1", ".c", ".cpp", ".h", ".hpp",
    ".java", ".go", ".rs", ".rb", ".php",
})

FILE_DIALOG_FILTER = (
    "Supported files (*.png *.jpg *.jpeg *.webp *.gif *.bmp *.pdf "
    "*.txt *.md *.csv *.json *.yaml *.yml *.toml *.ini *.log "
    "*.py *.js *.ts *.html *.css *.xml *.sql);;"
    "Images (*.png *.jpg *.jpeg *.webp *.gif *.bmp);;"
    "PDF (*.pdf);;"
    "Text & Code (*.txt *.md *.csv *.json *.yaml *.yml *.log *.py *.js *.ts);;"
    "All files (*)"
)

_DEFAULT_IMAGE_PROMPTS: dict[str, str] = {
    "en": "Please look at the attached file(s) and summarize or help with them.",
    "vi": "Hãy xem các tệp hoặc ảnh đính kèm dưới đây và tóm tắt hoặc giải thích giúp mình.",
}

_ERROR_MESSAGES: dict[str, dict[str, str]] = {
    "en": {
        "too_many": "You can attach up to {limit} files per message.",
        "too_large": "'{name}' is larger than {limit_mb} MB and was skipped.",
        "unsupported": "'{name}' is not a supported image, PDF, or text file.",
        "unreadable": "Could not read '{name}'.",
    },
    "vi": {
        "too_many": "Mỗi tin nhắn chỉ đính kèm tối đa {limit} tệp.",
        "too_large": "'{name}' vượt quá {limit_mb} MB nên đã bị bỏ qua.",
        "unsupported": "'{name}' không phải định dạng ảnh, PDF hoặc văn bản được hỗ trợ.",
        "unreadable": "Không đọc được tệp '{name}'.",
    },
}


@dataclass(frozen=True)
class ChatAttachment:
    """One validated file or pasted image ready to send with a chat message."""

    kind: AttachmentKind
    name: str
    mime_type: str
    data: bytes

    @property
    def size_label(self) -> str:
        """Human-readable byte size (e.g. ``42 KB`` or ``1.5 MB``)."""
        size = len(self.data)
        if size < 1024:
            return f"{size} B"
        if size < 1024 * 1024:
            return f"{max(1, round(size / 1024))} KB"
        return f"{size / (1024 * 1024):.1f} MB"


class AttachmentError(ValueError):
    """Raised when a pasted image or chosen file cannot be attached."""

    def __init__(self, reason: str, name: str = "", limit: int = 0) -> None:
        """Store the failure ``reason`` key and context for localization."""
        self.reason = reason
        self.name = name
        self.limit = limit
        super().__init__(format_attachment_error(reason, "en", name=name, limit=limit))


def max_attachments() -> int:
    """Maximum number of attachments allowed on a single chat message."""
    return max(1, int(config.get("chat.max_attachments", DEFAULT_MAX_ATTACHMENTS)))


def max_attachment_bytes() -> int:
    """Maximum allowed size in bytes for one attachment."""
    mb = float(config.get("chat.max_attachment_mb", DEFAULT_MAX_ATTACHMENT_MB))
    return max(1024, int(mb * 1024 * 1024))


def format_attachment_error(
    reason: str,
    language: str = "en",
    *,
    name: str = "",
    limit: int = 0,
) -> str:
    """Return a localized user-facing note explaining why an attachment was rejected."""
    templates = _ERROR_MESSAGES.get(language, _ERROR_MESSAGES["en"])
    template = templates.get(reason, templates["unreadable"])
    limit_mb = max(1, round(max_attachment_bytes() / (1024 * 1024)))
    return template.format(name=name, limit=limit or max_attachments(), limit_mb=limit_mb)


def _encode_qimage(image: QImage, fmt: str, quality: int = -1) -> bytes:
    """Serialize a ``QImage`` into ``fmt`` (``"PNG"`` or ``"JPEG"``) bytes in memory."""
    buf = QBuffer()
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    saved = image.save(buf, fmt, quality)
    buf.close()
    if not saved:
        raise AttachmentError("unreadable", name="image")
    return bytes(buf.data())


def _flatten_for_jpeg(image: QImage) -> QImage:
    """Paint an alpha-capable image onto white so JPEG encoding keeps clean colours."""
    if not image.hasAlphaChannel():
        return image
    flat = QImage(image.size(), QImage.Format.Format_RGB32)
    flat.fill(QColor(255, 255, 255))
    from PySide6.QtGui import QPainter

    painter = QPainter(flat)
    painter.drawImage(0, 0, image)
    painter.end()
    return flat


def attachment_from_qimage(
    image: QImage,
    name: str = "pasted-image.png",
    *,
    max_bytes: int | None = None,
) -> ChatAttachment:
    """Convert a ``QImage`` (e.g. from the clipboard) into a PNG/JPEG ``ChatAttachment``."""
    if image.isNull():
        raise AttachmentError("unreadable", name=name)
    limit = max_bytes if max_bytes is not None else max_attachment_bytes()
    data = _encode_qimage(image, "PNG")
    mime_type = "image/png"
    out_name = name
    if len(data) > limit:
        # Large desktop screenshots compress dramatically better as JPEG.
        jpeg_data = _encode_qimage(_flatten_for_jpeg(image), "JPEG", quality=88)
        if len(jpeg_data) <= limit:
            data = jpeg_data
            mime_type = "image/jpeg"
            out_name = str(Path(name).with_suffix(".jpg"))
        else:
            raise AttachmentError("too_large", name=name)
    return ChatAttachment(kind="image", name=out_name, mime_type=mime_type, data=data)


def _decode_text_bytes(raw: bytes, name: str) -> bytes:
    """Validate that ``raw`` is non-binary text and normalize it to UTF-8 bytes."""
    if b"\x00" in raw:
        raise AttachmentError("unsupported", name=name)
    for encoding in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            text = raw.decode(encoding)
            return text.encode("utf-8")
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace").encode("utf-8")


def load_attachment_from_path(
    path: Path | str,
    *,
    max_bytes: int | None = None,
) -> ChatAttachment:
    """Read and validate one local file (image, PDF, or text/code) into a ``ChatAttachment``."""
    file_path = Path(path)
    name = file_path.name or str(file_path)
    limit = max_bytes if max_bytes is not None else max_attachment_bytes()
    try:
        if not file_path.is_file():
            raise AttachmentError("unreadable", name=name)
        size = file_path.stat().st_size
    except OSError as exc:
        raise AttachmentError("unreadable", name=name) from exc

    if size > limit:
        raise AttachmentError("too_large", name=name)

    ext = file_path.suffix.lower()
    if ext not in IMAGE_EXTENSIONS and ext not in PDF_EXTENSIONS and ext not in TEXT_EXTENSIONS:
        raise AttachmentError("unsupported", name=name)

    try:
        raw = file_path.read_bytes()
    except OSError as exc:
        raise AttachmentError("unreadable", name=name) from exc

    if len(raw) > limit:
        raise AttachmentError("too_large", name=name)

    if ext in IMAGE_EXTENSIONS:
        if ext == ".bmp":
            image = QImage()
            if not image.loadFromData(raw, "BMP"):
                raise AttachmentError("unreadable", name=name)
            return attachment_from_qimage(
                image,
                name=str(Path(name).with_suffix(".png")),
                max_bytes=limit,
            )
        return ChatAttachment(kind="image", name=name, mime_type=IMAGE_EXTENSIONS[ext], data=raw)

    if ext in PDF_EXTENSIONS:
        return ChatAttachment(kind="pdf", name=name, mime_type=PDF_EXTENSIONS[ext], data=raw)

    normalized = _decode_text_bytes(raw, name)
    return ChatAttachment(kind="text", name=name, mime_type="text/plain", data=normalized)


def load_attachments_from_paths(
    paths: Sequence[Path | str],
    *,
    existing_count: int = 0,
    language: str = "en",
    max_count: int | None = None,
    max_bytes: int | None = None,
) -> tuple[list[ChatAttachment], list[str]]:
    """Load multiple files, enforcing count/size/type limits and collecting localized errors."""
    limit_count = max_count if max_count is not None else max_attachments()
    loaded: list[ChatAttachment] = []
    errors: list[str] = []
    too_many_reported = False

    for path in paths:
        if existing_count + len(loaded) >= limit_count:
            if not too_many_reported:
                errors.append(format_attachment_error("too_many", language, limit=limit_count))
                too_many_reported = True
            break
        try:
            loaded.append(load_attachment_from_path(path, max_bytes=max_bytes))
        except AttachmentError as exc:
            errors.append(format_attachment_error(exc.reason, language, name=exc.name))
    return loaded, errors


def attachments_from_mime_data(
    mime_data: QMimeData | None,
    *,
    existing_count: int = 0,
    next_image_index: int = 1,
    language: str = "en",
    max_count: int | None = None,
    max_bytes: int | None = None,
) -> tuple[list[ChatAttachment], list[str], bool]:
    """Extract pasted images or local file URLs from clipboard ``QMimeData``.

    Returns ``(attachments, error_notes, handled)``. When ``handled`` is ``False``, the
    clipboard holds neither an image nor local files (e.g. plain text) so standard text paste
    should run as usual.
    """
    if mime_data is None:
        return [], [], False

    limit_count = max_count if max_count is not None else max_attachments()

    if mime_data.hasUrls():
        local_paths = [Path(url.toLocalFile()) for url in mime_data.urls() if url.isLocalFile()]
        if local_paths:
            loaded, errors = load_attachments_from_paths(
                local_paths,
                existing_count=existing_count,
                language=language,
                max_count=limit_count,
                max_bytes=max_bytes,
            )
            return loaded, errors, True

    if mime_data.hasImage():
        if existing_count >= limit_count:
            note = format_attachment_error("too_many", language, limit=limit_count)
            return [], [note], True
        image_data = mime_data.imageData()
        image = image_data if isinstance(image_data, QImage) else QImage(image_data)
        name = f"pasted-image-{next_image_index}.png"
        try:
            att = attachment_from_qimage(image, name=name, max_bytes=max_bytes)
            return [att], [], True
        except AttachmentError as exc:
            note = format_attachment_error(exc.reason, language, name=exc.name)
            return [], [note], True

    return [], [], False


def make_thumbnail(data: bytes, max_width: int, max_height: int) -> QImage | None:
    """Decode image ``data`` and scale it cleanly inside ``(max_width, max_height)``."""
    image = QImage()
    if not image.loadFromData(data):
        return None
    if image.width() <= max_width and image.height() <= max_height:
        return image
    return image.scaled(
        max_width,
        max_height,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation,
    )


def build_user_content(
    text: str,
    attachments: Sequence[ChatAttachment] = (),
    *,
    language: str = "en",
) -> str | list[dict[str, Any]]:
    """Build the LangChain ``content`` payload for a user turn.

    Returns plain ``str`` when there are no attachments (keeping existing text-only behaviour
    identical), or a list of standard LangChain multimodal content blocks understood by both
    ``langchain-google-genai`` and ``langchain-openai``.
    """
    clean_text = text.strip()
    if not attachments:
        return clean_text

    prompt_text = clean_text or _DEFAULT_IMAGE_PROMPTS.get(language, _DEFAULT_IMAGE_PROMPTS["en"])
    blocks: list[dict[str, Any]] = [{"type": "text", "text": prompt_text}]
    for att in attachments:
        if att.kind == "image":
            b64 = base64.b64encode(att.data).decode("ascii")
            blocks.append({"type": "image", "base64": b64, "mime_type": att.mime_type})
        elif att.kind == "pdf":
            b64 = base64.b64encode(att.data).decode("ascii")
            blocks.append({
                "type": "file",
                "base64": b64,
                "mime_type": att.mime_type,
                "filename": att.name,
            })
        else:
            decoded = att.data.decode("utf-8", errors="replace")
            blocks.append({"type": "text", "text": f"[File: {att.name}]\n{decoded}"})
    return blocks
