"""Tests for chat.attachments: image paste, file validation and multimodal LLM payloads."""
import base64

import pytest
from PySide6.QtCore import QMimeData, QUrl
from PySide6.QtGui import QColor, QImage

from chat.attachments import (
    AttachmentError,
    ChatAttachment,
    attachment_from_qimage,
    attachments_from_mime_data,
    build_user_content,
    load_attachment_from_path,
    load_attachments_from_paths,
)


def _sample_image(width: int = 16, height: int = 16) -> QImage:
    """Create a small solid-colour QImage for clipboard / file tests."""
    img = QImage(width, height, QImage.Format.Format_ARGB32)
    img.fill(QColor(255, 120, 40))
    return img


def test_attachment_from_qimage_encodes_png(qapp):
    """A valid QImage becomes a PNG ChatAttachment."""
    att = attachment_from_qimage(_sample_image(), name="clip.png")
    assert att.kind == "image"
    assert att.mime_type == "image/png"
    assert att.name == "clip.png"
    assert att.data.startswith(b"\x89PNG")


def test_attachment_from_qimage_rejects_null_and_oversize(qapp):
    """Null images raise unreadable; images still above max_bytes after JPEG raise too_large."""
    with pytest.raises(AttachmentError) as null_err:
        attachment_from_qimage(QImage())
    assert null_err.value.reason == "unreadable"

    with pytest.raises(AttachmentError) as big_err:
        attachment_from_qimage(_sample_image(32, 32), max_bytes=10)
    assert big_err.value.reason == "too_large"


def test_load_attachment_from_path_supports_image_pdf_and_text(qapp, tmp_path):
    """Images (including BMP -> PNG), PDFs and plain text/code files are accepted."""
    bmp_path = tmp_path / "shot.bmp"
    assert _sample_image().save(str(bmp_path), "BMP")
    bmp_att = load_attachment_from_path(bmp_path)
    assert bmp_att.kind == "image"
    assert bmp_att.mime_type == "image/png"
    assert bmp_att.name == "shot.png"

    pdf_path = tmp_path / "doc.pdf"
    pdf_path.write_bytes(b"%PDF-1.4\n%%EOF\n")
    pdf_att = load_attachment_from_path(pdf_path)
    assert pdf_att.kind == "pdf"
    assert pdf_att.mime_type == "application/pdf"

    py_path = tmp_path / "hello.py"
    py_path.write_bytes(b"print('hi')\n")
    py_att = load_attachment_from_path(py_path)
    assert py_att.kind == "text"
    assert py_att.data == b"print('hi')\n"


def test_load_attachment_rejects_unsupported_binary_and_oversize(tmp_path):
    """Unsupported extensions, binary files disguised as .txt and oversized files fail cleanly."""
    exe_path = tmp_path / "app.exe"
    exe_path.write_bytes(b"MZ")
    with pytest.raises(AttachmentError) as exe_err:
        load_attachment_from_path(exe_path)
    assert exe_err.value.reason == "unsupported"

    bin_txt = tmp_path / "fake.txt"
    bin_txt.write_bytes(b"abc\x00def")
    with pytest.raises(AttachmentError) as bin_err:
        load_attachment_from_path(bin_txt)
    assert bin_err.value.reason == "unsupported"

    big_txt = tmp_path / "huge.txt"
    big_txt.write_bytes(b"a" * 2048)
    with pytest.raises(AttachmentError) as size_err:
        load_attachment_from_path(big_txt, max_bytes=1024)
    assert size_err.value.reason == "too_large"


def test_load_attachments_enforces_count_limit_and_localizes_errors(tmp_path):
    """Only up to ``max_count`` valid files are loaded and errors use the chosen language."""
    paths = []
    for i in range(3):
        p = tmp_path / f"note{i}.txt"
        p.write_text(f"line {i}", encoding="utf-8")
        paths.append(p)
    loaded, errors = load_attachments_from_paths(
        paths, existing_count=4, language="vi", max_count=5
    )
    assert len(loaded) == 1
    assert len(errors) == 1 and "tối đa 5" in errors[0]


def test_attachments_from_mime_data_handles_image_urls_and_plain_text(qapp, tmp_path):
    """Clipboard images and local file URLs are handled; plain text falls through."""
    img_mime = QMimeData()
    img_mime.setImageData(_sample_image())
    loaded, errors, handled = attachments_from_mime_data(img_mime, next_image_index=2)
    assert handled is True and not errors
    assert len(loaded) == 1 and loaded[0].name == "pasted-image-2.png"

    txt_path = tmp_path / "readme.md"
    txt_path.write_text("# Hi", encoding="utf-8")
    url_mime = QMimeData()
    url_mime.setUrls([QUrl.fromLocalFile(str(txt_path))])
    loaded_url, errors_url, handled_url = attachments_from_mime_data(url_mime)
    assert handled_url is True and not errors_url
    assert len(loaded_url) == 1 and loaded_url[0].name == "readme.md"

    text_mime = QMimeData()
    text_mime.setText("just text")
    loaded_txt, errors_txt, handled_txt = attachments_from_mime_data(text_mime)
    assert handled_txt is False and loaded_txt == [] and errors_txt == []


def test_build_user_content_formats_multimodal_blocks():
    """Plain text stays str; attachments produce standard image/file/text blocks."""
    assert build_user_content("hello") == "hello"

    img = ChatAttachment(kind="image", name="a.png", mime_type="image/png", data=b"\x89PNG")
    pdf = ChatAttachment(kind="pdf", name="b.pdf", mime_type="application/pdf", data=b"%PDF")
    txt = ChatAttachment(kind="text", name="c.txt", mime_type="text/plain", data=b"note")
    blocks = build_user_content("", [img, pdf, txt], language="vi")

    assert isinstance(blocks, list)
    assert blocks[0]["type"] == "text" and "tệp hoặc ảnh" in blocks[0]["text"]
    assert blocks[1] == {
        "type": "image",
        "base64": base64.b64encode(b"\x89PNG").decode("ascii"),
        "mime_type": "image/png",
    }
    assert blocks[2] == {
        "type": "file",
        "base64": base64.b64encode(b"%PDF").decode("ascii"),
        "mime_type": "application/pdf",
        "filename": "b.pdf",
    }
    assert blocks[3] == {"type": "text", "text": "[File: c.txt]\nnote"}
