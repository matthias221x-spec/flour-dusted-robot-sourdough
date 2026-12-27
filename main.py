#!/usr/bin/env python3
"""The flour-dusted robot presents its sourdough.

One warm picture, no caption: a tiny earnest kitchen robot, white
with flour from antenna to wheels, holding up a hilariously
lopsided loaf like a trophy. The illustration was generated with an
image model from a prompt written for this bounty; this program
serves the shipped image.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1_048_576


def serve() -> int:
    source = os.path.join(HERE, "entry.jpg")
    size = os.path.getsize(source)
    if not 0 < size <= MAX_BYTES:
        raise ValueError(f"sourdough picture is {size} bytes, over the gate")
    with open(source, "rb") as picture:
        if picture.read(2) != b"\xff\xd8":
            raise ValueError("the loaf must arrive as a JPEG")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(source, os.path.join(folder, "entry.png"))
    return size


if __name__ == "__main__":
    served = serve()
    print(f"proudly presenting: one lopsided sourdough ({served} bytes)")
