#!/usr/bin/env python3
"""Render the shared Markdown documents into PDFs, the same files in "RCHub Go" and "RCHub X":
USER_MANUAL.md -> USER_MANUAL.pdf, FEATURES.md -> FEATURES.pdf.

Animated GIFs are replaced by their still in media/manual/stills/.
Needs the GitHub CLI (gh, for GitHub's own Markdown rendering) and Google Chrome.

Usage: python3 tools/docs_pdf.py [NAME ...]   (default: all documents)
"""
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
FOLDERS = ["RCHub Go", "RCHub X"]
DOCS = ["USER_MANUAL", "FEATURES"]

CSS = """
@page { size: A4; margin: 12mm 12mm 12mm 12mm;
  @top-left { content: "TITLE"; font: 8.5pt 'PT Sans', Helvetica, Arial, sans-serif; color: #888; }
  @top-right { content: "firmware VERSION"; font: 8.5pt 'PT Sans', Helvetica, Arial, sans-serif; color: #888; }
  @bottom-left { content: "skygadgets.shop"; font: 8.5pt 'PT Sans', Helvetica, Arial, sans-serif; color: #888; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 8.5pt 'PT Sans', Helvetica, Arial, sans-serif; color: #888; }
}
@page :first { @top-left { content: none; } @top-right { content: none; } }
.contacts { float: right; width: 76mm; margin: 2mm 0 0 6mm; padding: 5pt 9pt; border: 1pt solid #e87818; border-radius: 4pt; background: #fff3e8; font-size: 8.5pt; line-height: 1.5; }
.contacts b { display: block; color: #c4600c; margin-bottom: 1pt; }
.contacts span { display: inline-block; width: 15mm; color: #666; }
.contacts a { white-space: nowrap; }
img[src*="theme-"] { width: 26mm; }
.shots { float: right; clear: right; margin: 0 0 4pt 8pt; }
.shots .row { display: flex; gap: 3pt; }
.shots .callout { width: 0; min-width: 100%; box-sizing: border-box; margin: 5pt 0 0; }
.shots img { margin: 0; }
h2 { clear: both; }
.markdown-heading:has(#controls) { break-before: page; }
ul, ol, .callout { display: flow-root; }
.callout { border-left: 4pt solid #e87818; background: #fff3e8; border-radius: 3pt; padding: 5pt 9pt; margin: 8pt 0; break-inside: avoid; }
.callout p { margin: 0; }
.callout b { color: #c4600c; }
body { font-family: 'PT Sans', Helvetica, Arial, sans-serif; font-size: 9pt; line-height: 1.34; color: #222; }
p { margin: 0 0 5pt; }
h1 { font-size: 22pt; margin: 0 0 4pt; }
.titleblock { display: flow-root; margin-bottom: 4pt; }
.titleblock h1 { font-size: 25pt; letter-spacing: -0.3pt; white-space: nowrap; margin: 8pt 0 3pt; }
.titleblock p { font-size: 11pt; color: #666; margin: 0; }
.titleblock .contacts { margin-top: 0; }
h2 { font-size: 14pt; border-bottom: 2px solid #e87818; padding-bottom: 2pt; margin: 11pt 0 5pt; break-after: avoid; }
h3 { font-size: 11pt; margin: 9pt 0 4pt; break-after: avoid; }
img { break-inside: avoid; margin: 4pt 3pt 4pt 0; image-rendering: pixelated; width: 30mm; height: auto; }
img[src$=".png"], img[src$=".gif"] { border: 2.5pt solid #3a3a3a; border-radius: 4pt; }
img[src$=".jpg"] { width: 96mm; }
img[src$=".jpg"] { image-rendering: auto; }
img[src$=".svg"] { image-rendering: auto; margin: 1mm 0; }
.pair img { width: 92mm; margin: 1mm 0; }
.pair { display: flex; justify-content: space-between; }
code { font-family: Menlo, monospace; font-size: 8.5pt; background: #f2f2f2; padding: 0 2pt; border-radius: 2pt; }
a { color: #c4600c; text-decoration: none; }
ul, ol { padding-left: 16pt; margin: 0 0 5pt; }
li { margin: 0.5pt 0; }
p, li { orphans: 3; widows: 3; }
p:has(+ p img) { break-after: avoid; }
"""


def slug(text):
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    return re.sub(r"[^a-z0-9 -]", "", text).replace(" ", "-")


def short(url):
    return re.sub(r"^(?:https?://(?:www[.])?|mailto:)", "", url)


def build(md):
    md = re.sub(r"media/manual/([a-z-]+)\.gif", r"media/manual/stills/\1.png", md)
    html = subprocess.run(["gh", "api", "markdown", "--input", "-"], input=json.dumps({"text": md, "mode": "markdown"}),
                          capture_output=True, text=True, check=True).stdout
    # ids for the in-page links, plain absolute paths for the images
    html = re.sub(r"<(h[1-3])(?: [^>]*)?>(.*?)</\1>", lambda m: f'<{m[1]} id="{slug(m[2])}">{m[2]}</{m[1]}>', html)
    html = re.sub(r'<a [^>]*class="anchor"[^>]*>.*?</a>', "", html, flags=re.S)
    html = re.sub(r'<a [^>]*href="[^"]*media/manual/[^"]*"[^>]*>(<img[^>]*>)</a>', r"\1", html)
    html = re.sub(r'src="[^"]*?(media/manual/[^"]+)"', lambda m: f'src="file://{ROOT}/{m[1]}"', html)
    html = re.sub(r'href="(DEMO\.txt)"', r'href="https://github.com/skygadgetsab/rchub/blob/main/\1"', html)
    # GitHub alerts (> [!TIP]) come out of the plain markdown mode as blockquotes
    html = re.sub(r"<blockquote>\s*<p>\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*?)</p>\s*</blockquote>",
                  lambda m: f'<div class="callout"><p><b>{m[1].title()}:</b> {m[2]}</p></div>', html, flags=re.S)
    html = re.sub(r'<div class="markdown-heading">(<h1 .*?</h1>)</div>', r"\1", html, flags=re.S)
    # paragraphs of 1-3 screenshots float to the right of the text around them
    def shots(m):
        imgs = re.findall(r"<img [^>]*>", m[1])
        if sum(".svg" in i for i in imgs) > 1:
            return f'<div class="pair">{"".join(imgs)}</div>'
        if len(imgs) > 3:
            return f'<p style="clear: both">{"".join(imgs)}</p>'
        if any(".svg" in i for i in imgs):
            return m[0]
        return f'<div class="shots"><div class="row">{"".join(imgs)}</div></div>'
    html = re.sub(r"<p>((?:\s*<img [^>]*>\s*)+)</p>", shots, html)
    # callouts right after a screenshot block go into it, under the screenshots
    html = re.sub(r'(<div class="shots">.*?</div>)</div>((?:\s*<div class="callout"><p>.*?</p></div>)+)',
                  lambda m: m[1] + m[2] + "</div>", html, flags=re.S)
    # the Contacts section becomes a box in the top right corner of page 1
    m = re.search(r'(?:<div class="markdown-heading">)?<h2 id="contacts">Contacts</h2>(?:</div>)?\s*<ul>(.*?)</ul>', html, flags=re.S)
    if m:
        html = html[:m.start()] + html[m.end():]
        rows = re.findall(r"<li>\s*([^:<]+):\s*<a href=\"([^\"]+)\"", m[1])
        box = "".join(f'<div><span>{k}</span> <a href="{u}">{short(u)}</a></div>' for k, u in rows)
        html = re.sub(r"(<h1[^>]*>.*?</h1>)", lambda h: f'<aside class="contacts">{box}</aside>{h[1]}', html, count=1, flags=re.S)
    # title block: contacts box, title and subtitle, closed by an orange rule
    html = re.sub(r'((?:<aside class="contacts">.*?</aside>)?<h1 .*?</h1>\s*<p>.*?</p>)',
                  r'<header class="titleblock">\1</header>', html, count=1, flags=re.S)
    title = re.search(r"^# (.+)$", md, flags=re.M)[1].strip()
    version = re.search(r"firmware (v[0-9.]*[0-9])", md)[1]
    css = CSS.replace("TITLE", title).replace("VERSION", version)
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>{html}</body></html>'


def render(name):
    md = open(os.path.join(ROOT, f"{name}.md"), encoding="utf-8").read()
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    page = os.path.join(ROOT, "build", f"{name}.html")
    open(page, "w", encoding="utf-8").write(build(md))
    pdf = os.path.join(ROOT, "build", f"{name}.pdf")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", f"file://{page}"], check=True, capture_output=True)
    for folder in FOLDERS:
        dst = os.path.join(ROOT, folder, f"{name}.pdf")
        shutil.copyfile(pdf, dst)
        print(dst)


def main():
    for name in sys.argv[1:] or DOCS:
        render(name)


if __name__ == "__main__":
    sys.exit(main())
