"""Write the selected illustration to the contest output directory."""

import os
from hashlib import sha256
from pathlib import Path
from struct import unpack_from


MAX_BYTES = 1_000_000
PICTURE_SHA256 = "856a1b439b400723dca7c1c42866bb7620a704fcedf539633d76940130a111d0"


def validate(picture: bytes) -> None:
    if len(picture) >= MAX_BYTES:
        raise ValueError("Picture exceeds the size budget")
    if not picture.startswith(b"\xff\xd8") or not picture.endswith(b"\xff\xd9"):
        raise ValueError("Missing JPEG start or end marker")

    # Walk the length-prefixed segments of our baseline JPEG to its frame.
    offset = 2
    while offset + 4 <= len(picture):
        prefix, marker, length = unpack_from(">BBH", picture, offset)
        if prefix != 0xFF or length < 2 or offset + 2 + length > len(picture):
            raise ValueError("Damaged JPEG header")
        if marker == 0xC0:
            if length < 8:
                raise ValueError("Incomplete JPEG frame header")
            height, width = unpack_from(">HH", picture, offset + 5)
            if (width, height) != (1024, 1024):
                raise ValueError("Expected a 1024 by 1024 picture")
            break
        if marker == 0xDA:
            raise ValueError("Scan precedes the JPEG frame")
        offset += 2 + length
    else:
        raise ValueError("Missing baseline JPEG frame")

    # A damaged scan can still have a valid header and end marker.
    if sha256(picture).hexdigest() != PICTURE_SHA256:
        raise ValueError("Picture differs from the selected artwork")


def main() -> None:
    source = Path(__file__).resolve().with_name("picture.jpg")
    with source.open("rb") as stream:
        picture = stream.read(MAX_BYTES)
    validate(picture)
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(picture)


if __name__ == "__main__":
    main()
