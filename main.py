#!/usr/bin/env python3
"""Copy the competition contact sheet to the requested output path."""

import os
from pathlib import Path
import shutil


def main():
    source = Path(__file__).resolve().parent / "keyframes.jpg"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(destination)


if __name__ == "__main__":
    main()
