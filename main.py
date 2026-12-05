#!/usr/bin/env python3
"""Draw the Cutest Puppy — make.fun u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.

Writes one image of a cute puppy to /output/entry.png.

The puppy picture is bundled with this program as puppy.png.b64: the
1024x1024 PNG encoded as a single line of base64 text, so the
repository holds no binary files. The picture itself is original work
made for this entry in the build session: a cream golden-retriever
puppy with oversized glossy eyes, floppy ears, a pink bow, a little
pink tongue blep, tiny paws and a plush bone, on a soft pastel
background with hearts — the winning cute-puppy motif (big eyes +
bow + blep + plush toy), face filling the frame so the "aww" lands
at first glance.

This program decodes it at runtime and writes the exact PNG bytes to
the output path, so both sandbox runs produce identical bytes.

No network access, no randomness, no third-party dependencies: only
the Python 3.13 standard library is used. Deterministic by construction.
"""

import base64
import os

# Puppy picture bundled in this repository, next to this file, as base64 text.
PUPPY_B64_FILENAME = "puppy.png.b64"

# Required output path for the competition.
OUTPUT_PATH = "/output/entry.png"

# Hard limits from the competition brief (checked after the copy).
MAX_BYTES = 1_048_576  # 1 MiB
MAX_DIMENSION = 1024


def _repo_path(filename):
    """Resolve a file bundled next to this script, wherever it is run from."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, filename)


def _png_dimensions(path):
    """Read width/height from a PNG header (bytes 16..24), stdlib only."""
    with open(path, "rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("output is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def write_entry():
    """Decode the bundled puppy picture and write the exact PNG bytes out."""
    source = _repo_path(PUPPY_B64_FILENAME)
    if not os.path.isfile(source):
        raise FileNotFoundError("bundled puppy picture missing: %s" % source)

    with open(source, "r", encoding="ascii") as f:
        # Strip every whitespace character, so line endings or a
        # trailing newline in the bundled text can never break the decode.
        encoded = "".join(f.read().split())
    try:
        png_bytes = base64.b64decode(encoded, validate=True)
    except Exception as exc:
        raise ValueError("bundled puppy picture is not valid base64: %s" % exc)

    # Fail early, before writing anything, if the decoded bytes are
    # not a PNG at all or already break the competition's gate.
    if png_bytes[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled puppy picture is not a PNG file")
    if len(png_bytes) > MAX_BYTES:
        raise ValueError(
            "bundled picture is %d bytes, over the 1 MiB limit" % len(png_bytes)
        )
    width = int.from_bytes(png_bytes[16:20], "big")
    height = int.from_bytes(png_bytes[20:24], "big")
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            "bundled picture is %dx%d, over the 1024x1024 limit"
            % (width, height)
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(png_bytes)

    size = os.path.getsize(OUTPUT_PATH)
    if size > MAX_BYTES:
        raise ValueError(
            "output is %d bytes, over the 1 MiB limit" % size
        )
    out_width, out_height = _png_dimensions(OUTPUT_PATH)
    if out_width > MAX_DIMENSION or out_height > MAX_DIMENSION:
        raise ValueError(
            "output is %dx%d, over the 1024x1024 limit" % (out_width, out_height)
        )
    return OUTPUT_PATH, size, out_width, out_height


def main():
    """Entry point: write the puppy picture and report what was written."""
    try:
        path, size, width, height = write_entry()
    except Exception as exc:
        print("error: %s" % exc)
        raise SystemExit(1)
    print("wrote %s (%d bytes, %dx%d)" % (path, size, width, height))


if __name__ == "__main__":
    main()
