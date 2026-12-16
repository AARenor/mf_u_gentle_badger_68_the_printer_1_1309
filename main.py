#!/usr/bin/env python3
"""Write one short text for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "The toner is fine. The paper is fine. There is a moth in the tray that has been sitting on page four for an hour, and I've decided not to disturb it."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
