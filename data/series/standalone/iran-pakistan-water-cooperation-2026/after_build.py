"""Run after build_article.py for this page only: tables that fit a phone (the last column was off screen at the
template's 480 px minimum). Usage, from the repo root:
  python3 data/series/standalone/iran-pakistan-water-cooperation-2026/after_build.py"""
import pathlib
SLUG = "iran-pakistan-water-cooperation-2026"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")
s = s.replace('<div class="tw"><table>', '<div class="tw"><table style="min-width:0!important">')
p.write_text(s, encoding="utf-8")
