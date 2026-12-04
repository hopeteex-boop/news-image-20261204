#!/usr/bin/env python3
"""news-image-20261204 entry program: copy the bundled entry.png to
/output/entry.png.

Deterministic, standard library only: no network, no randomness, no
timestamps in the output. Outside the grader's container,
MAKEFUN_OUTPUT_DIR stands in for /output, mirroring the kit starter.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT_DIR / "entry.png")


if __name__ == "__main__":
    main()
