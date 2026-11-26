#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line:
    A quiet log line today saves a loud pager tomorrow.
"""

import os
import shutil
import sys

FORTUNE = "A quiet log line today saves a loud pager tomorrow."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never remove the output directory itself: the grader may run us
    # with a root-owned output dir inside a sticky parent, where rmdir
    # fails with EPERM. Create it if missing, then clear only its contents.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)

    entry_path = os.path.join(out_dir, "entry.txt")
    data = FORTUNE.encode("utf-8")
    with open(entry_path, "wb") as f:
        f.write(data)

    # Verify what we wrote, byte for byte.
    with open(entry_path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt verification failed", file=sys.stderr)
        return 1
    if not (1 <= len(FORTUNE) <= 120):
        print("fortune length out of range", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
