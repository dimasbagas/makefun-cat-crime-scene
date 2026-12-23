#!/usr/bin/env python3
"""Write the cat crime-scene entry image for the make.fun bounty.

The wordless artwork ships beside this file as art.png (1024x1024).
Running the program copies it to /output/entry.png for the judge.
"""

import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024


def main() -> None:
    source = Path(__file__).resolve().parent / "art.png"
    data = source.read_bytes()
    assert len(data) <= MAX_BYTES, f"art.png is {len(data)} bytes, over 1 MiB"
    # Bounty gate: a whole PNG/JPEG, exactly 1024x1024, no words in the
    # picture. Check the PNG signature and IHDR dimensions first.
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "art.png is not a PNG"
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), f"art.png is {width}x{height}"
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)
    print(f"wrote {output} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
