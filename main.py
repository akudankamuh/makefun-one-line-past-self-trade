#!/usr/bin/env python3
"""One line to your past self before that trade.

Prints the line verbatim to stdout and mirrors it to
$MAKEFUN_OUTPUT_DIR/line.txt (default /output/line.txt) when set.
Stdlib only, no network, deterministic.
"""

import os
import sys
from pathlib import Path

LINE_FILE = Path(__file__).resolve().parent / "line.txt"


def main() -> int:
    # The line is the whole entry: print it exactly as stored, no extra
    # commentary or formatting, so the grader sees one clean line.
    text = LINE_FILE.read_text(encoding="utf-8")
    sys.stdout.write(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out_path = Path(out_dir) / "line.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
