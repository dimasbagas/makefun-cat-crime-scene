#!/usr/bin/env python3
"""Write the wordless cat crime-scene entry image for the make.fun bounty."""

import shutil
from pathlib import Path


def main() -> None:
    # Bounty gate: one intact 1024x1024 PNG, at most 1 MiB, no words.
    source = Path(__file__).resolve().parent / "art.png"
    assert source.stat().st_size <= 1024 * 1024
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.png"
        shutil.copyfile(source, target)
    except OSError:
        target = Path.cwd() / "entry.png"
        shutil.copyfile(source, target)
    print(target)


if __name__ == "__main__":
    main()
