#!/usr/bin/env python3
"""news-image-20261128 entry (Python 3.13, standard library only).

The image is drawn by draw_news_image.py (Pillow, from reporting verified
against 28 November 2026 news) and shipped as entry.png beside this file;
this program copies it to /output/entry.png. Deterministic: the same bytes
on every run, no network.
"""
import os
import shutil

_HERE = os.path.dirname(os.path.abspath(__file__))
_OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(_OUT, exist_ok=True)
shutil.copyfile(os.path.join(_HERE, "entry.png"),
                os.path.join(_OUT, "entry.png"))
