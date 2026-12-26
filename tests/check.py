"""Run two independent exports from outside the source directory."""

import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]


def export() -> bytes:
    with TemporaryDirectory() as folder:
        destination = Path(folder) / "output"
        subprocess.run(
            [sys.executable, "-P", "-s", str(ROOT / "main.py")],
            cwd=folder,
            env={**os.environ, "MAKEFUN_OUTPUT_DIR": str(destination)},
            check=True,
            timeout=1,
        )
        entry = destination / "entry.png"
        if list(destination.iterdir()) != [entry]:
            raise AssertionError("Expected only entry.png")
        return entry.read_bytes()


def main() -> None:
    first, second = export(), export()
    if first != second or first != (ROOT / "picture.jpg").read_bytes():
        raise AssertionError("Exported bytes differ")
    if len(first) >= 1_000_000:
        raise AssertionError("Oversized entry")
    if not first.startswith(b"\xff\xd8\xff") or not first.endswith(b"\xff\xd9"):
        raise AssertionError("Bad JPEG signature or end marker")

    # This particular export has an 8-bit baseline frame with three components.
    frame = first.index(b"\xff\xc0\x00\x11\x08", 2, first.index(b"\xff\xda"))
    height = int.from_bytes(first[frame + 5 : frame + 7], "big")
    width = int.from_bytes(first[frame + 7 : frame + 9], "big")
    if (width, height) != (1024, 1024):
        raise AssertionError(f"Unexpected dimensions {width} x {height}")
    print(f"Two identical exports, {width} x {height}, {len(first)} bytes")


if __name__ == "__main__":
    main()
