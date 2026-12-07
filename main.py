"""Astral Age — entry program.

This program hands the judge its view of the entry: the pre-built
keyframes sheet (keyframes.jpg), a contact sheet of eight stills taken
from video.mp4 with the exact ffmpeg commands from the competition rules.
It copies that sheet to the output directory as entry.png and prints the
path of the copy.

The program uses the standard library only and does no rendering: it runs
in the make.fun sandbox with no network and a 60 second limit, so it is a
plain copier. The video itself was made beforehand by make_video.py,
whose source ships in this repository.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "keyframes.jpg"), out)
    print(out)


if __name__ == "__main__":
    main()
