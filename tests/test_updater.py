"""Tests for the GitHub Releases auto-updater."""
from __future__ import annotations

import hashlib
from pathlib import Path

import pytest
import requests

import updater


@pytest.mark.parametrize(
    ("remote", "current", "expected"),
    [
        ("0.4.1", "0.4.0", True),
        ("v0.4.1", "0.4.0-rc.1", True),
        ("0.4.0", "0.4.0-rc.1", True),
        ("0.4.0-rc.2", "0.4.0-rc.1", True),
        ("0.4.1", "0.4.1.dev3+gabc1234", True),
        ("0.4.1.dev3+gabc1234", "0.4.0", True),
        ("0.4.1", "0.4.1", False),
        ("0.4.0", "0.4.1", False),
        ("0.4.1", "dev", False),
    ],
)
def test_is_newer(remote, current, expected):
    """SemVer comparison handles release, rc, dev, and ``dev`` fallback."""
    assert updater.is_newer(remote, current) is expected


def test_install_mode_detects_installer_vs_portable(tmp_path):
    """Presence of Inno Setup's ``unins000.exe`` distinguishes installed vs portable."""
    exe = tmp_path / "Lavenzure.exe"
    exe.write_bytes(b"")
    assert updater.install_mode(exe) == "portable"
    (tmp_path / "unins000.exe").write_bytes(b"")
    assert updater.install_mode(exe) == "installer"


def test_fetch_latest_release_parses_assets(monkeypatch):
    """Parses the GitHub Releases JSON payload into installer + zip + sha256 URLs."""
    payload = {
        "tag_name": "v0.4.2",
        "html_url": "https://github.com/ArrayPowerPlay/lavenzure-pet/releases/tag/v0.4.2",
        "assets": [
            {
                "name": "Lavenzure-Setup-0.4.2-win-x64.exe",
                "browser_download_url": "https://example.test/setup.exe",
            },
            {
                "name": "Lavenzure-Setup-0.4.2-win-x64.exe.sha256",
                "browser_download_url": "https://example.test/setup.exe.sha256",
            },
            {
                "name": "Lavenzure-0.4.2-win-x64.zip",
                "browser_download_url": "https://example.test/app.zip",
            },
            {
                "name": "Lavenzure-0.4.2-win-x64.zip.sha256",
                "browser_download_url": "https://example.test/app.zip.sha256",
            },
        ],
    }

    class FakeResponse:
        status_code = 200
        ok = True

        def json(self):
            return payload

    monkeypatch.setattr(requests, "get", lambda *a, **kw: FakeResponse())
    info = updater.fetch_latest_release("ArrayPowerPlay/lavenzure-pet")
    assert info is not None
    assert info.version == "0.4.2"
    assert info.installer_url == "https://example.test/setup.exe"
    assert info.installer_sha256_url == "https://example.test/setup.exe.sha256"
    assert info.zip_url == "https://example.test/app.zip"
    assert info.zip_sha256_url == "https://example.test/app.zip.sha256"


def test_fetch_latest_release_handles_network_error(monkeypatch):
    """Network errors become ``UpdateError`` instead of crashing."""
    def boom(*_args, **_kwargs):
        raise requests.ConnectionError("offline")

    monkeypatch.setattr(requests, "get", boom)
    with pytest.raises(updater.UpdateError):
        updater.fetch_latest_release("ArrayPowerPlay/lavenzure-pet")


def test_verify_sha256(tmp_path):
    """Checksum verification matches ``<hex> *<filename>`` and rejects tampering."""
    target = tmp_path / "pkg.bin"
    data = b"lavenzure-binary"
    target.write_bytes(data)
    good = hashlib.sha256(data).hexdigest()
    assert updater.verify_sha256(target, f"{good} *pkg.bin\n")
    assert not updater.verify_sha256(target, f"{'0' * 64} *pkg.bin\n")


def test_download_and_prepare_verifies_checksum(monkeypatch, tmp_path):
    """Downloads the matching package and rejects it if SHA-256 does not match."""
    payload = b"installer-bytes"
    good_sha = hashlib.sha256(payload).hexdigest()
    files = {
        "https://example.test/Lavenzure-Setup-0.4.2-win-x64.exe": payload,
        "https://example.test/Lavenzure-Setup-0.4.2-win-x64.exe.sha256": (
            f"{good_sha} *Lavenzure-Setup-0.4.2-win-x64.exe\n".encode("ascii")
        ),
    }

    class FakeStream:
        def __init__(self, content: bytes) -> None:
            self._content = content
            self.headers = {"Content-Length": str(len(content))}

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def raise_for_status(self):
            return None

        def iter_content(self, chunk_size=65536):
            yield self._content

    monkeypatch.setattr(requests, "get", lambda url, **_kw: FakeStream(files[url]))
    release = updater.ReleaseInfo(
        version="0.4.2",
        tag="v0.4.2",
        html_url="https://example.test/release",
        installer_url="https://example.test/Lavenzure-Setup-0.4.2-win-x64.exe",
        installer_sha256_url="https://example.test/Lavenzure-Setup-0.4.2-win-x64.exe.sha256",
    )
    mode, path = updater.download_and_prepare(release, mode="installer")
    assert mode == "installer"
    assert path.read_bytes() == payload

    files["https://example.test/Lavenzure-Setup-0.4.2-win-x64.exe.sha256"] = b"deadbeef *x\n"
    with pytest.raises(updater.UpdateError, match="SHA-256"):
        updater.download_and_prepare(release, mode="installer")


def test_build_update_script_for_installer_and_portable():
    """Generated ``.cmd`` waits for the running PID, applies the update, and relaunches."""
    app_dir = Path(r"C:\Users\me\AppData\Local\Programs\Lavenzure")
    setup_script = updater.build_update_script(
        "installer", Path(r"C:\Temp\Lavenzure-Setup-0.4.2-win-x64.exe"), app_dir, 1234
    )
    assert "Wait-Process -Id 1234" in setup_script
    assert "/SILENT /NORESTART /CLOSEAPPLICATIONS" in setup_script
    assert str(app_dir / "Lavenzure.exe") in setup_script

    zip_script = updater.build_update_script(
        "portable", Path(r"C:\Temp\Lavenzure-0.4.2-win-x64.zip"), app_dir, 5678
    )
    assert "Wait-Process -Id 5678" in zip_script
    assert "Expand-Archive" in zip_script
    assert "xcopy" in zip_script
    assert str(app_dir / "Lavenzure.exe") in zip_script
