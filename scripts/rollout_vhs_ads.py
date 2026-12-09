#!/usr/bin/env python3
"""Idempotent VHS Ark ad-safe retro VHS 90s branding rollout for the static, noindex Render preview.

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
    # 1990s video-club branding. Preserve YouTube player, original links, noindex and ad placeholders.
    page = (page.replace('content="#100f10"', 'content="#e6dac5"')
                 .replace('content="#ffe6bd"', 'content="#e6dac5"')
                 .replace('THE MAGNETIC MEMORY PROJECT', 'THE VIDEO CLUB THAT NEVER CLOSED')
                 .replace('PLAY IT BACK. KEEP IT ALIVE.', 'BE KIND. REWIND. REPEAT.'))
    if (page.count('class="ad-slot"') != 2
            or page.index('data-ad-placement="above-video"') > page.index(player)
            or page.rindex('class="ad-slot"') < page.index(player)):
        raise SystemExit(f"Invalid top/bottom ad layout: {path}")
    if 'content="#100f10"' in page:
        raise SystemExit(f"Old dark theme meta persists: {path}")
    if page != path.read_text(encoding="utf-8"):
        path.write_text(page, encoding="utf-8")
        updated += 1
style = CSS.read_text(encoding="utf-8")
if "THE LIVING ROOM, 1994" not in style or "color-scheme:dark" in style:
    raise SystemExit("Vintage video-club stylesheet missing or dark theme came back")
print(f"Verified {len(paths)} 90s-style film pages with separate above/below video ad placeholders; updated {updated}")
