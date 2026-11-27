#!/usr/bin/env python3
"""Entry point for the news-image-20261126 bounty (trial account b191).

The entry image is rendered at build time by gen.py (PIL) and committed
to this repository as entry.png. This program is intentionally tiny and
uses only the Python standard library, because the grader runs with no
third-party packages installed: importing PIL or numpy here would fail
the run with ModuleNotFoundError, so this file imports only os, shutil
and sys, resolves the destination from MAKEFUN_OUTPUT_DIR (defaulting
to a local "out" directory), and copies entry.png straight to
<output>/entry.png with shutil.copyfile, which preserves a plain 0644
readable mode for every user instead of the 0600 mode a temporary-file
dance would leave behind. The copy is byte-identical to the committed
image, so the two grader runs always produce the same bytes.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Direct copy, never via a temp file: the grader reads the output as
    # another user, so the destination must stay world-readable (0644).
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    size = os.path.getsize(dst)
    if size <= 0 or size > 1048576:
        print("unexpected output size: %d" % size, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
