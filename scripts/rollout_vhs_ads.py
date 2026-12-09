#!/usr/bin/env python3
"""Idempotent VHS Ark ad placeholder rollout for the static, noindex Render preview.

This never enables ad-network JavaScript or payment collection.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FILMS = ROOT / "public" / "films"
CSS = ROOT / "public" / "styles.css"
paths = sorted(FILMS.glob("*/index.html"))
if len(paths) != 215:
    raise SystemExit(f"Expected exactly 215 film pages, found {len(paths)}")
updated = 0
for path in paths:
    page = path.read_text(encoding="utf-8")
    player = '<div class="video-stage">'
    if page.count(player) != 1:
        raise SystemExit(f"Missing or duplicate video stage: {path}")
    if 'data-ad-placement="above-video"' not in page:
        matches = re.findall(r'<aside class="ad-slot" aria-label="Advertisement">[\s\S]*?</aside>', page)
        if len(matches) != 1:
            raise SystemExit(f"Expected exactly one baseline ad: {path}")
        top = matches[0].replace('class="ad-slot"', 'class="ad-slot" data-ad-placement="above-video"', 1).replace("AD SPACE · 01", "AD SPACE · TOP", 1)
        page = page.replace(player, top + player, 1)
        path.write_text(page, encoding="utf-8")
        updated += 1
    if (page.count('class="ad-slot"') != 2
            or page.index('data-ad-placement="above-video"') > page.index(player)
            or page.rindex('class="ad-slot"') < page.index(player)):
        raise SystemExit(f"Invalid top/bottom ad layout: {path}")
style = CSS.read_text(encoding="utf-8")
marker = "/* VHS Ark preview top ad slot (outside player). */"
if marker not in style:
    style += '\n' + marker + '\n' + '.film-page > .ad-slot[data-ad-placement="above-video"]{margin:28px auto 10px;min-height:98px;max-width:980px;background:#151416}\n' + '@media(max-width:630px){.film-page > .ad-slot[data-ad-placement="above-video"]{margin:20px auto 8px;min-height:86px}}\n'
    CSS.write_text(style, encoding="utf-8")
print(f"Verified {len(paths)} film pages with separate above-video and below-video ad placeholders; updated {updated}")
