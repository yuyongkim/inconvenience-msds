"""liblouis, loaded from wherever it was installed, behind two functions.

English and Spanish label braille come from liblouis rather than from code in
this repository. Both codes have maintained tables there (en-ueb-g1/g2, es-g1)
written by the braille authorities' own transcribers, and reimplementing them
would only add a second, less tested opinion of the same rules. Korean is the
exception: the published encoder (`pipeline.ko_braille`) is the reference here,
and liblouis's Korean tables are used only as the comparison baseline.

The Python binding on PyPI (`louis`) ships without the shared library on
Windows, so the DLL and tables are located explicitly. `LIBLOUIS_HOME` points
at an unpacked release (the directory holding `bin/` and `share/`); the default
is the dev-cache location this machine uses, kept off the C: drive.
"""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

DEFAULT_HOME = Path(r"E:\dev-cache\liblouis")


class LiblouisUnavailable(RuntimeError):
    """liblouis could not be loaded; English/Spanish transcription is off."""


def _home() -> Path:
    return Path(os.environ.get("LIBLOUIS_HOME", DEFAULT_HOME))


def table_dir() -> Path:
    return _home() / "share" / "liblouis" / "tables"


@lru_cache(maxsize=1)
def _louis():
    home = _home()
    dll_dir = home / "bin"
    if not (dll_dir / "liblouis.dll").exists() and os.name == "nt":
        raise LiblouisUnavailable(
            f"liblouis.dll not found under {dll_dir}. Unpack a liblouis Windows "
            "release there or set LIBLOUIS_HOME."
        )
    if os.name == "nt":
        os.add_dll_directory(str(dll_dir))
    os.environ.setdefault("LOUIS_TABLEPATH", str(table_dir()))
    try:
        import louis  # noqa: PLC0415 — deferred so the rest of the package imports without it
    except (ImportError, OSError, AttributeError) as exc:
        raise LiblouisUnavailable(str(exc)) from exc
    return louis


def available() -> bool:
    try:
        _louis()
    except LiblouisUnavailable:
        return False
    return True


def version() -> str:
    return _louis().version()


def _tables(table: str) -> list[str]:
    # unicode.dis makes liblouis emit and accept Unicode braille (U+2800 block),
    # which is what every other module in this repository speaks.
    base = table_dir()
    return [str(base / "unicode.dis"), str(base / table)]


def translate(table: str, text: str) -> str:
    """Print text to Unicode braille with one liblouis table."""
    return _louis().translateString(_tables(table), text)


def back_translate(table: str, braille: str) -> str:
    """Unicode braille back to print with the same table."""
    return _louis().backTranslateString(_tables(table), braille)
