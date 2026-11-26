#!/usr/bin/env python3
"""Ship the pre-rendered 26 November 2026 morning front page.

Standard library only, so grading needs no PIL or fonts: this program
checks the bundled PNG and copies it to the output directory
(MAKEFUN_OUTPUT_DIR when set, else the first argument, else /output).
"""

import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1024 * 1024
WANT_SIZE = (1024, 1024)


def pick_output_dir():
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def load_checked_poster(path):
    blob = path.read_bytes()
    if len(blob) > LIMIT_BYTES:
        raise ValueError("poster.png is over the 1 MiB limit")
    if not blob.startswith(PNG_MAGIC):
        raise ValueError("poster.png does not start with the PNG signature")
    if len(blob) < 24 or blob[12:16] != b"IHDR":
        raise ValueError("poster.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != WANT_SIZE:
        raise ValueError(f"poster.png is {width}x{height}, want 1024x1024")
    return blob


def main():
    here = Path(__file__).resolve().parent
    payload = load_checked_poster(here / "poster.png")
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.png").write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
