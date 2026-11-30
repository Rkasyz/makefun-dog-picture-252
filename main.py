#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entrypoint (Python 3, standard library only).

Copies the entry image, entry.png beside this file, to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).

The copy is written directly with open(..., "wb"): no temporary file is
ever created inside the output directory, so the output folder holds
exactly one file. The bytes are validated before writing (PNG or JPEG magic, dimensions
at most 1024x1024, at most 1 MiB; a PNG must also carry a complete
IEND trailer) and verified after writing by SHA-256.
"""
import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"
# A whole PNG ends with the 12-byte IEND chunk: zero length, type IEND,
# CRC 0xAE426082. Anything after it would mean the file is not one image.
PNG_IEND = b"\x00\x00\x00\x00IEND\xaeB`\x82"
# JPEG Start-Of-Frame markers that carry width and height (baseline and
# progressive, excluding the lossless/arithmetic variants the gate never
# needs to distinguish from).
JPEG_SOF = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
            0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def png_dimensions(data):
    """Return (width, height) of a PNG, or fail if its header is broken."""
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one is expected")
    return struct.unpack(">II", data[16:24])


def jpeg_dimensions(data):
    """Return (width, height) of a JPEG by scanning for its SOF marker."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            fail("entry.png has a broken JPEG marker segment")
        marker = data[pos + 1]
        if marker == 0xD8:  # SOI, no length field
            pos += 2
            continue
        if marker == 0xD9:  # EOI reached without any SOF marker
            break
        if marker in JPEG_SOF:
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2:
            fail("entry.png has a JPEG segment with an invalid length")
        pos += 2 + length
    fail("entry.png has no JPEG Start-Of-Frame marker")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source) or os.path.islink(source):
        fail(f"{source} is not a regular file")
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        fail(f"cannot read {source}: {exc}")

    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} byte limit")
    if data[:8] == PNG_MAGIC:
        width, height = png_dimensions(data)
        if not data.endswith(PNG_IEND):
            fail("entry.png does not end with a complete IEND chunk")
    elif data[:3] == JPEG_MAGIC:
        width, height = jpeg_dimensions(data)
    else:
        fail("entry.png starts with neither the PNG nor the JPEG magic bytes")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        fail(f"entry.png is {width}x{height}, over the "
             f"{MAX_WIDTH}x{MAX_HEIGHT} limit")

    digest = hashlib.sha256(data).hexdigest()

    os.makedirs(out_dir, exist_ok=True)
    # Direct write to the final path: never a temp file inside /output.
    with open(dest, "wb") as handle:
        handle.write(data)
    os.chmod(dest, 0o644)

    with open(dest, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != digest:
        fail("SHA-256 mismatch after writing entry.png")
    if len(written) != len(data):
        fail("byte count mismatch after writing entry.png")

    print(f"wrote {dest} ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
