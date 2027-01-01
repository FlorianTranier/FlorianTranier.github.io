#!/usr/bin/env python3
"""Redraws the share images (og:image) from the drawings in index.html. Needs Firefox.
Run it after changing a product drawing: python3 assets/share/render.py"""
import base64, re, subprocess, tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent

font = base64.b64encode((ROOT / "assets/fonts/onest-latin.woff2").read_bytes()).decode()
css = (ROOT / "style.css").read_text().replace("assets/fonts/onest-latin.woff2", f"data:font/woff2;base64,{font}")
css += """
body { width: 1200px; height: 630px; padding: 32px 40px; overflow: hidden; }
.go-anim { animation: none !important; }
.sheet, .products { height: 566px; margin: 0; }
.panel { padding: 26px 30px; }
.panel .draw { flex: 1 1 0; height: auto; min-height: 0; margin: 0; stroke-width: 4px; }
.draw .thin { stroke-width: 2px; }
.card { display: block; }
.card .panel { display: grid; grid-template: auto 1fr / 240px 1fr; gap: 20px 0; height: 568px; }
.card h1 { grid-column: 1 / -1; font-size: 84px; letter-spacing: -0.035em; line-height: 1; }
.card p { align-self: end; margin: 0; font-size: 32px; font-weight: 600; }
.card .draw { height: 100%; }
.home { grid-template-columns: repeat(24, 1fr); grid-template-rows: 214px 1fr 1fr; }
.home .panel { padding: 20px; }
.home .name { grid-area: 1 / 1 / 2 / 17; padding: 26px 24px; }
.home h1 { font-size: 92px; letter-spacing: -0.035em; line-height: 1; }
.home .name p { margin-top: 14px; font-size: 36px; font-weight: 600; }
.home .jonction { grid-area: 1 / 17 / 2 / 25; }
.home .hub { grid-area: 2 / 1 / 4 / 10; }
.home .gam8 { grid-area: 2 / 10 / 4 / 20; }
.home .cre8 { grid-area: 2 / 20 / 4 / 25; }
"""


def cards(index):
    home = (ROOT / index).read_text()
    products = home[home.index('id="products"'):home.index('id="work"')]
    drawings = {}
    for kind, body in re.findall(r'<article class="panel (\w+)[^"]*">(.*?)</article>', products, re.S):
        page, name = re.search(r'<a href="([\w-]+)\.html">([^<]+)', body).groups()
        drawings[kind] = page, name, re.search(r"<svg.*?</svg>", body, re.S).group()
    assert len(drawings) == 7, f"expected 7 product drawings in {index}, found {list(drawings)}"
    result = {
        page: f'<div class="sheet card"><div class="panel"><h1>{name}</h1><p>Florian Tranier</p>{svg}</div></div>'
        for page, name, svg in drawings.values()
    }
    result["home"] = (
        '<div class="sheet products home"><div class="panel name"><h1>Florian Tranier</h1><p>Backend &amp; DevOps · Toulouse</p></div>'
        + "".join(f'<div class="panel {k}">{drawings[k][2]}</div>' for k in ("jonction", "hub", "gam8", "cre8"))
        + "</div>"
    )
    return result


images = cards("index.html")
# A French image exists only where the drawing holds translated text.
images |= {f"{page}-fr": body for page, body in cards("fr/index.html").items() if body != images[page]}

with tempfile.TemporaryDirectory() as tmp:
    for page, body in images.items():
        source = Path(tmp, f"{page}.html")
        source.write_text(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style><body>{body}')
        subprocess.run(
            ["firefox", "--headless", "--no-remote", "--profile", tmp, "--window-size=1200,630",
             "--screenshot", OUT / f"{page}.png", source.as_uri()],
            check=True, capture_output=True, timeout=60,
        )
        print(f"{page}.png")
