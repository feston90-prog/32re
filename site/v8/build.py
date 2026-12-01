#!/usr/bin/env python3
"""Build version 8 of the Prime Solutions website.

Pages live in src/pages/*.html with a small header (title / description / nav), a blank line, then the body.
Blocks available in a body: {{WORK}} (full selected-work gallery), {{WORK_PREVIEW}} (six items for the home page),
{{NDA}}, {{CLOSING}}.
Output: dist/ (upload to the web host) and dist/_preview/ (claude.ai preview, home page = home.html).
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
EMAIL = "Feston@primesolutionscoltd.com"
LEFT = [("about", "about.html", "About us"), ("quality", "quality.html", "Quality"), ("lighting", "lighting.html", "Lighting")]
RIGHT = [("components", "components.html", "Components"), ("contact", "contact.html", "Contact")]
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">\n'
         '<link rel="stylesheet" href="styles.css">')

# Selected work: (image, title, materials/description, kind, padded product shot?)
WORK = [
    ("room-three-tier-pendant", "Three-tier linen pendant", "Linen shades, brass details. Shown in a living room.", "room", False),
    ("pendant-three-tier-linen", "Three-tier linen pendant", "Stacked linen shades on fine suspension wires, brass centre detail.", "pendant", True),
    ("room-floor-lamp", "Linen floor lamp", "Brushed brass stand, wide linen cone shade.", "room", False),
    ("floor-lamp-linen-brass", "Linen floor lamp", "Slim brushed brass stand, flat round base, linen cone shade.", "floor", True),
    ("pendant-double-cone-red", "Double-cone pendant", "Cream fabric with contrasting red edge, brushed brass stem.", "pendant", True),
    ("pendant-double-cone-linen", "Double-cone pendant, linen", "The same design in natural linen.", "pendant", True),
    ("room-paper-lantern", "Paper lantern pendant", "Pleated paper, dark wooden rings. Shown above a living room.", "room", False),
    ("pendant-paper-lantern", "Paper lantern pendant", "Pleated paper shade on a fine frame, wooden top and bottom rings.", "pendant", True),
    ("room-tiered-pendant", "Tiered pendant with trim", "Cream fabric cones with red edging.", "room", False),
    ("pendant-tiered-red-trim", "Tiered pendant with trim", "Three cones of decreasing size, red edging, brass finial.", "pendant", True),
    ("pendant-wave", "Wave pendant", "Flowing shade, natural outer surface and white underside.", "pendant", True),
    ("pendant-travertine", "Travertine pendant", "Solid stone cylinder with a natural porous surface, focused downlight.", "pendant", False),
]
PREVIEW = ["room-floor-lamp", "pendant-three-tier-linen", "pendant-wave", "room-paper-lantern", "pendant-travertine", "pendant-tiered-red-trim"]


def figure(item):
    img, title, desc, kind, pad = item
    cls = "ph pad" if pad else "ph room"
    return (f'<figure data-kind="{kind}"><div class="{cls}"><img src="img/{img}.jpg" alt="{title}" loading="lazy"></div>'
            f'<figcaption><b>{title}</b>{desc}</figcaption></figure>')


def work_full():
    return '<div class="work four" id="work">\n' + "\n".join(figure(w) for w in WORK) + "\n</div>"


def work_preview():
    by = {w[0]: w for w in WORK}
    return '<div class="work">\n' + "\n".join(figure(by[k]) for k in PREVIEW) + "\n</div>"


NDA = """<div class="nda">
  <svg viewBox="0 0 44 44" aria-hidden="true"><rect x="8" y="20" width="28" height="18" rx="3"/><path d="M14 20 v-6 a8 8 0 0 1 16 0 v6"/><circle cx="22" cy="29" r="2.5"/></svg>
  <div><h3 style="margin-bottom:8px">Your designs stay yours.</h3><p>We are glad to sign an NDA before you share any drawings. Your designs are never sold or reused, and we only show products our clients have allowed us to show.</p></div>
</div>"""

CLOSING = f"""<section class="band closing"><div class="wrap">
  <h2>We would love to hear about your project.</h2>
  <p class="lead">Send us a sketch, a render or a drawing. We reply personally with questions, suggestions and a quote. No obligation.</p>
  <div class="cta"><a class="btn" href="contact.html">Get in touch</a><a class="mail" href="mailto:{EMAIL}?subject=New%20project%20inquiry">{EMAIL}</a></div>
</div></section>"""


def header(active):
    def ul(items, cls):
        return f'<ul class="{cls}">' + "".join(
            f'<li><a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{l}</a></li>' for k, h, l in items) + "</ul>"
    return (f'<header><nav class="nav" aria-label="Main">{ul(LEFT, "left")}'
            f'<a class="logo" href="index.html">prime solutions<span>.</span></a>{ul(RIGHT, "right")}</nav></header>')


FOOTER = f"""<footer><div class="wrap">
  <div><b>Prime Solutions Co., Ltd.</b><p style="margin-top:10px;max-width:42ch">Danish-led ODM manufacturing of high-end lighting and precision components. Every step controlled directly by us.</p></div>
  <div><b>Pages</b><ul>{"".join(f'<li><a href="{h}">{l}</a></li>' for _, h, l in LEFT + RIGHT)}</ul></div>
  <div><b>Contact</b><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Replies personally, in English</li></ul></div>
  <p class="legal">© 2026 Prime Solutions Co., Ltd.</p>
</div></footer>"""


def parse(path):
    head, body = path.read_text().split("\n\n", 1)
    meta = {k.strip(): v.strip() for k, _, v in (l.partition(":") for l in head.splitlines())}
    return meta, body


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    prev = DIST / "_preview"
    prev.mkdir(parents=True)
    for d in (DIST, prev):
        shutil.copy(SRC / "styles.css", d / "styles.css")
        shutil.copytree(SRC / "img", d / "img")
    blocks = {"{{WORK}}": work_full(), "{{WORK_PREVIEW}}": work_preview(), "{{NDA}}": NDA, "{{CLOSING}}": CLOSING}
    for page in sorted((SRC / "pages").glob("*.html")):
        meta, body = parse(page)
        for k, v in blocks.items():
            body = body.replace(k, v)
        title = "Prime Solutions Co., Ltd." if page.stem == "index" else f'{meta["title"]} · Prime Solutions'
        head = f'<title>{title}</title>\n<meta name="description" content="{meta["description"]}">\n{FONTS}'
        content = f"{header(meta.get('nav', ''))}\n<main>\n{body.strip()}\n</main>\n{FOOTER}\n"
        doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
               '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
               f'{head}\n</head>\n<body>\n{content}</body>\n</html>\n')
        (DIST / page.name).write_text(doc)
        if page.stem == "index":
            (prev / "home.html").write_text(f'{head}\n<meta name="claude:viewport-fit-sides" content="cover">\n'
                                            + content.replace('href="index.html"', 'href="./"'))
        else:
            (prev / page.name).write_text(doc.replace('href="index.html"', 'href="./"'))
        print("built", page.name)


if __name__ == "__main__":
    main()
