"""Build the Windows release: ``Lavenzure-<version>-win-x64.zip`` and installer ``.exe``.

Usage (Windows, from the project folder)::

    uv run python scripts/build.py            # version from the latest git tag
    uv run python scripts/build.py 0.1.0      # explicit version (used by CI)
    uv run python scripts/build.py 0.1.0 --require-installer

Steps: write ``src/_version.py`` -> PyInstaller (``lavenzure.spec``) -> zip the ``Lavenzure``
folder (with ``LICENSE`` when the repo has one) -> Inno Setup installer (``scripts/lavenzure.iss``,
when Inno Setup 6 is installed) -> SHA-256 files. Build on Windows, not in WSL.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
BUILD = ROOT / "build"
ISS_FILE = ROOT / "scripts" / "lavenzure.iss"


def find_iscc() -> Path | None:
    """Locate the Inno Setup 6 command-line compiler (``ISCC.exe``), if installed."""
    on_path = shutil.which("iscc") or shutil.which("ISCC")
    if on_path:
        return Path(on_path)
    for env_var in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"):
        base = os.environ.get(env_var)
        if not base:
            continue
        candidate = Path(base) / "Inno Setup 6" / "ISCC.exe"
        if candidate.is_file():
            return candidate
    return None


def write_sha256(path: Path) -> str:
    """Write ``<filename>.sha256`` next to ``path`` and return the hex digest."""
    checksum = sha256_of(path)
    (path.parent / f"{path.name}.sha256").write_text(
        f"{checksum} *{path.name}\n", encoding="ascii"
    )
    print(f"{path}  ({path.stat().st_size / 1e6:.0f} MB)\nSHA256 {checksum}")
    return checksum


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Parse CLI arguments for the release build script."""
    parser = argparse.ArgumentParser(description="Build Lavenzure Windows release artifacts.")
    parser.add_argument("version", nargs="?", help="Explicit version (e.g. 0.3.0 or v0.3.0).")
    parser.add_argument(
        "--require-installer",
        action="store_true",
        help="Fail if Inno Setup 6 (ISCC.exe) is not found.",
    )
    return parser.parse_args(argv[1:])


def run(*command: str) -> None:
    """Run a command in the project folder; stop the build if it fails."""
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def zip_folder(folder: Path, target: Path) -> None:
    """Zip ``folder`` so that extracting gives one ``Lavenzure`` folder."""
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                archive.write(path, Path(folder.name) / path.relative_to(folder))


def sha256_of(path: Path) -> str:
    """Hex SHA-256 of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main(argv: list[str]) -> int:
    """Run the whole build; returns the process exit code."""
    args = parse_args(argv)
    version_args = [args.version] if args.version else []
    result = subprocess.run([sys.executable, "scripts/write_version.py", *version_args],
                            cwd=ROOT, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        return result.returncode
    version = result.stdout.strip()
    print(f"Building Lavenzure {version}")

    for folder in (DIST, BUILD):
        shutil.rmtree(folder, ignore_errors=True)
    run(sys.executable, "scripts/run_pyinstaller.py", "--noconfirm", "--clean",
        "--distpath", str(DIST), "--workpath", str(BUILD), "lavenzure.spec")

    app_folder = DIST / "Lavenzure"
    license_file = ROOT / "LICENSE"
    if license_file.is_file():
        shutil.copy2(license_file, app_folder / "LICENSE")

    archive = DIST / f"Lavenzure-{version}-win-x64.zip"
    zip_folder(app_folder, archive)
    write_sha256(archive)

    iscc = find_iscc()
    if iscc is None:
        message = (
            "Inno Setup 6 (ISCC.exe) not found; skipping installer build. "
            "Install Inno Setup 6 to build Lavenzure-Setup-<ver>-win-x64.exe."
        )
        if args.require_installer:
            print(message, file=sys.stderr)
            return 1
        print(message)
        return 0

    run(str(iscc), f"/DMyAppVersion={version}", str(ISS_FILE))
    installer = DIST / f"Lavenzure-Setup-{version}-win-x64.exe"
    write_sha256(installer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
