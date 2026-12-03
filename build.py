#!/usr/bin/env python3
"""Builds index.html from src/template.html by inlining the card art.
Run:  python3 build.py   (no dependencies)"""
from pathlib import Path
root = Path(__file__).parent
t = (root / "src/template.html").read_text(encoding="utf-8")
strip = lambda p: (root / p).read_text(encoding="utf-8").replace(' xmlns="http://www.w3.org/2000/svg"', "", 1)
out = t.replace("__BACK_SVG__", strip("src/card-back.svg")).replace("__FRONT_FRAME__", strip("src/card-front.svg"))
assert "__BACK_SVG__" not in out and "__FRONT_FRAME__" not in out
(root / "index.html").write_text(out, encoding="utf-8")
print(f"index.html built ({len(out):,} bytes)")
