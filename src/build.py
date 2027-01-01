"""Put the garden data into the page:  python3 src/build.py"""
from pathlib import Path

here = Path(__file__).resolve().parent
page = (here / "page.html").read_text(encoding="utf-8")
(here.parent / "index.html").write_text(page.replace("/*DATA*/", (here / "data.json").read_text(encoding="utf-8")), encoding="utf-8")
