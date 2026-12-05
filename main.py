#!/usr/bin/env python3
"""Copy the bundled front-page image to the grader output path.

The image is rendered at build time and shipped in this repository as
entry.png. This program only copies its bytes to /output/entry.png, so
every run writes exactly the same file, with no network and no imports
beyond the standard library.
"""

import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as fh:
        data = fh.read()

    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1

    if len(data) > 1048576:
        print("entry.png exceeds the 1 MiB limit", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
