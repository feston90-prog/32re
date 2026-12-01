#!/usr/bin/env python3
"""Combine the built site (site/dist) into ONE self-contained HTML file:
all six pages, styles and photos inside, so it opens directly in Chrome."""
import base64, re, sys
from pathlib import Path
DIST = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).parent.parent / "share" / "prime-solutions-website.html")
PAGES = ["index", "about", "quality", "lighting", "components", "contact"]
KEY = {"index": "home"}
def key(p): return KEY.get(p, p)

def inline_imgs(html):
    def rep(m):
        f = DIST / m.group(1)
        if not f.exists():
            return m.group(0)
        return 'src="data:image/jpeg;base64,' + base64.b64encode(f.read_bytes()).decode() + '"'
    return re.sub(r'src="(img/[^"]+)"', rep, html)

def relink(html):
    for p in PAGES:
        html = html.replace(f'href="{p}.html"', f'href="#{key(p)}"')
    return html.replace(' aria-current="page"', '')

first = (DIST / "index.html").read_text()
head_title = "Prime Solutions Co., Ltd."
header = relink(re.search(r"<header>.*?</header>", first, re.S).group(0))
footer = relink(re.search(r"<footer>.*?</footer>", first, re.S).group(0))
css = (DIST / "styles.css").read_text()
sections = []
for p in PAGES:
    doc = (DIST / f"{p}.html").read_text()
    main = re.search(r"<main>(.*)</main>", doc, re.S).group(1)
    title = re.search(r"<title>(.*?)</title>", doc).group(1)
    sections.append(f'<div class="page" id="page-{key(p)}" data-title="{title}" hidden>\n{relink(main)}\n</div>')

script = """<script>
{
  const pages = [...document.querySelectorAll('.page')];
  const links = [...document.querySelectorAll('.nav ul a')];
  function show() {
    const k = (location.hash || '#home').slice(1);
    const target = document.getElementById('page-' + k) || document.getElementById('page-home');
    pages.forEach(p => p.hidden = p !== target);
    links.forEach(a => a.getAttribute('href') === '#' + target.id.slice(5) ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
    document.title = target.dataset.title;
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', show);
  show();
}
</script>"""

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{head_title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
{css}
</style>
</head>
<body>
{header}
<main>
{chr(10).join(sections)}
</main>
{footer}
{script}
</body>
</html>
"""
html = inline_imgs(html)
OUT.write_text(html)
print(OUT, len(html.encode()) // 1024, "KB")
