#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Entry program for the make.fun image bounty. The artwork lives next
to this file as entry.png; running the program copies it to the
output location the grader expects, /output/entry.png.
"""

import os
import shutil
import sys


def source_path():
    """Return the path of the bundled artwork beside this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def looks_like_png(path):
    """Check the file starts with the PNG signature."""
    with open(path, "rb") as handle:
        return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE


def copy_artwork(source, destination):
    """Copy the artwork to destination, creating folders as needed."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    shutil.copyfile(source, destination)
    return destination


def main():
    source = source_path()
    if not os.path.isfile(source):
        print("missing artwork: " + source, file=sys.stderr)
        return 1
    if not looks_like_png(source):
        print("artwork is not a PNG: " + source, file=sys.stderr)
        return 1
    destination = os.path.join("/output", "entry.png")
    try:
        written = copy_artwork(source, destination)
    except OSError:
        fallback = os.path.join(os.getcwd(), "output", "entry.png")
        written = copy_artwork(source, fallback)
    size = os.path.getsize(written)
    if size > 1024 * 1024:
        print("warning: artwork exceeds 1 MiB", file=sys.stderr)
    print("wrote " + written)
    print("bytes " + str(size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
