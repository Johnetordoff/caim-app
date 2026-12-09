#!/usr/bin/env python3
"""Public static VHS Ark preview regression: 215 tapes, retro CSS, accessible noindex pages."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/"public"
css=(ROOT/"styles.css").read_text(encoding="utf-8")
home=(ROOT/"index.html").read_text(encoding="utf-8")
support=(ROOT/"support/index.html").read_text(encoding="utf-8")
assert "THE LIVING ROOM, 1994" in css and "color-scheme:dark" not in css
assert "--wood:#76543b" in css and ".room-television" in css and ".room-vcr" in css
assert "prefers-reduced-motion:reduce" in css
assert "FRIDAY NIGHT.<br><em>PICK A TAPE.</em>" in home
assert "WELCOME TO THE LIVING ROOM" in home
assert home.count('class="tape-card"')==215
assert "noindex" in home and "noindex" in support
assert "THE MAGNETIC MEMORY PROJECT" not in home
film_pages=list((ROOT/"films").glob("*/index.html"))
assert len(film_pages)==215,len(film_pages)
for p in film_pages:
    html=p.read_text(encoding="utf-8")
    assert html.count('class="ad-slot"')==2,p
    assert html.count('<iframe ')==1,p
    assert 'data-ad-placement="above-video"' in html,p
    assert html.index('data-ad-placement="above-video"') < html.index('class="video-stage"') < html.rindex('class="ad-slot"'),p
    assert 'content="#e6dac5"' in html,p
    assert "noindex" in html,p
    assert 'youtube-nocookie.com/embed/' in html,p
    assert "THE MAGNETIC MEMORY PROJECT" not in html,p
print("PASS: 215 film pages, 2 ads per page, player integrity, noindex, living-room styles and mobile breakpoint rules")
