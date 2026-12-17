"""Write one short bug-report subject line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Reported the printer as broken for a week; it was out of paper, and I am the one who fills the paper."


def output_directory() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, otherwise /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
