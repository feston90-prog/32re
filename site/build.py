#!/usr/bin/env python3
"""Build the Prime Solutions website.

Each page in src/pages/*.html starts with a small header:
    title: Page title
    description: One sentence for search engines
    nav: about            (which menu item is active; empty for home)

followed by a blank line and the page body. The body can use these blocks:
    {{LAMP}}  the drawing-to-lamp illustration
    {{PRODS}} the six product tiles
    {{NDA}}   the "your designs stay yours" note
    {{CTA}}   the contact band shown at the bottom of most pages

Output:
    dist/*.html      complete pages, ready to upload to any web host
    dist/styles.css  shared styles
    dist/_preview/   copy used for the claude.ai preview (home.html is the page itself)
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
EMAIL = "Feston@primesolutionscoltd.com"
MENU = [("about", "about.html", "About us"), ("quality", "quality.html", "Quality"),
        ("lighting", "lighting.html", "Lighting"), ("components", "components.html", "Components"),
        ("contact", "contact.html", "Contact")]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">\n'
         '<link rel="stylesheet" href="styles.css">')

NDA = """<div class="nda">
  <svg viewBox="0 0 44 44" aria-hidden="true"><rect x="8" y="20" width="28" height="18" rx="3"/><path d="M14 20 v-6 a8 8 0 0 1 16 0 v6"/><circle cx="22" cy="29" r="2.5"/></svg>
  <div><h3 style="margin-bottom:8px">Your designs stay yours.</h3><p>We are glad to sign an NDA before you share any drawings. Your designs are never sold or reused, and we only show products our clients have allowed us to show.</p></div>
</div>"""

CTA = f"""<section class="band contact"><div class="wrap">
  <div style="display:flex;flex-direction:column;gap:20px">
    <h2>We would be glad to hear about your project.</h2>
    <p class="lead">Whether it is a new lamp or a set of components, send us what you have. We will reply personally with questions, suggestions and a quote.</p>
    <div class="cta">
      <a class="btn" href="contact.html">Contact us</a>
      <a class="mail" href="mailto:{EMAIL}?subject=New%20project%20inquiry">{EMAIL}</a>
    </div>
    <p class="reassure">No obligation. Every inquiry is read and answered personally.</p>
  </div>
  <div class="send">
    <h3>Helpful to include in your first email</h3>
    <ul><li>Sketches, renders or CAD drawings (STEP, DWG, PDF)</li><li>Materials and finishes you have in mind</li><li>Estimated quantities</li><li>Target market, for certification</li><li>Your timeline</li></ul>
  </div>
</div></section>"""


def header(active):
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a></li>'
        for key, href, label in MENU)
    return f"""<header><nav class="nav" aria-label="Main">
  <a class="logo" href="index.html">Prime Solutions <span>Co., Ltd.</span></a>
  <ul>{links}</ul>
  <a class="btn" href="contact.html">Start a project</a>
</nav></header>"""


FOOTER = f"""<footer><div class="wrap">
  <div><b>Prime Solutions Co., Ltd.</b><p style="margin-top:8px;max-width:40ch">Danish-led ODM manufacturer of high-end lighting and precision components, China.</p></div>
  <div><b>Pages</b><ul>{"".join(f'<li><a href="{h}">{l}</a></li>' for _, h, l in MENU)}</ul></div>
  <div><b>Contact</b><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Replies in English</li></ul></div>
  <p class="legal">© 2026 Prime Solutions Co., Ltd.</p>
</div></footer>"""


def parse(path):
    head, body = path.read_text().split("\n\n", 1)
    meta = {k.strip(): v.strip() for k, _, v in (line.partition(":") for line in head.splitlines())}
    return meta, body


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copy(SRC / "styles.css", DIST / "styles.css")
    (DIST / "_preview").mkdir()
    shutil.copy(SRC / "styles.css", DIST / "_preview" / "styles.css")
    shutil.copytree(SRC / "img", DIST / "img")
    shutil.copytree(SRC / "img", DIST / "_preview" / "img")
    blocks = {"{{LAMP}}": (SRC / "lamp.svg").read_text(), "{{PRODS}}": (SRC / "prods.html").read_text(),
              "{{NDA}}": NDA, "{{CTA}}": CTA}
    for page in sorted((SRC / "pages").glob("*.html")):
        meta, body = parse(page)
        for k, v in blocks.items():
            body = body.replace(k, v)
        title = meta["title"]
        full_title = "Prime Solutions Co., Ltd." if page.stem == "index" else f"{title} · Prime Solutions"
        head = (f'<title>{full_title}</title>\n<meta name="description" content="{meta["description"]}">\n'
                f'{FONTS}')
        content = f"{header(meta.get('nav', ''))}\n<main>\n{body.strip()}\n</main>\n{FOOTER}\n"
        doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
               '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
               f'{head}\n</head>\n<body>\n{content}</body>\n</html>\n')
        (DIST / page.name).write_text(doc)
        # claude.ai preview: the home page is the artifact itself, so "Home" links point to "./"
        prev = DIST / "_preview"
        if page.stem == "index":
            (prev / "home.html").write_text(
                f'{head}\n<meta name="claude:viewport-fit-sides" content="cover">\n'
                + content.replace('href="index.html"', 'href="./"'))
        else:
            (prev / page.name).write_text(doc.replace('href="index.html"', 'href="./"'))
        print("built", page.name)


if __name__ == "__main__":
    main()
