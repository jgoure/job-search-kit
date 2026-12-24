#!/usr/bin/env python3
"""Render a resume or cover letter written in Markdown to a letter-size PDF.

usage: python3 render_pdf.py resume|cover input.md output.pdf

Needs only Python 3 and a Chromium-based browser (Chrome, Brave, Edge or
Chromium). Set JOB_SEARCH_BROWSER to the browser's path if it isn't found.

Markdown understood: # name, the contact line right after it, ## sections,
### Title · 2020 – 2024, **Company** · Location · 2020 – 2024, - bullets,
**bold**, *italic* and [links](https://example.com).
"""
import glob
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
]
COMMANDS = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "brave-browser", "microsoft-edge"]

CSS = """@page{size:letter;margin:0.6in 0.7in}
body{font-family:'Liberation Sans',Arial,Helvetica,sans-serif;font-size:10.2pt;line-height:1.3;color:#111;margin:0}
h1{font-size:20pt;margin:0 0 2pt}
.contact{margin:0 0 8pt;color:#333}
h2{font-size:10.5pt;color:#1f4e8c;text-transform:uppercase;letter-spacing:.06em;border-bottom:1px solid #1f4e8c;margin:10pt 0 4pt;padding-bottom:1pt}
h2,.role,.co{break-after:avoid}
p{margin:0 0 5pt} ul{margin:0 0 4pt;padding-left:15pt} li{margin:0 0 2pt;break-inside:avoid}
p,li{text-wrap:pretty}
a{color:inherit}
.role,.co{display:flex;justify-content:space-between;margin:6pt 0 2pt} .co{margin-top:2pt}
.role span,.co span{white-space:nowrap;padding-left:10pt;color:#333}
"""
COVER_CSS = "body{font-size:10.8pt;line-height:1.4} p{margin:0 0 9pt}"
DATES = r"((?:[A-Z][a-z]{2} )?\d{4}(?: [–-] .+)?)"


def find_browser():
    override = os.environ.get("JOB_SEARCH_BROWSER")
    if override:
        return override
    for path in CANDIDATES:
        if os.path.exists(path):
            return path
    for name in COMMANDS:
        path = shutil.which(name)
        if path:
            return path
    bundled = sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))
    if bundled:
        return bundled[-1]
    sys.exit("No Chromium-based browser found. Install one or set JOB_SEARCH_BROWSER.")


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|mailto:[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"(?<!\*)\*(?!\*)(.+?)\*", r"<em>\1</em>", text)


def to_html(markdown, kind):
    out, para, in_list, want_contact = [], [], False, False

    def flush():
        if para:
            joiner = "<br>" if kind == "cover" else " "
            out.append("<p>%s</p>" % joiner.join(inline(x) for x in para))
            para.clear()

    for line in markdown.replace("\\~", "~").splitlines():
        line = line.rstrip()
        if in_list and not line.startswith("- "):
            out.append("</ul>")
            in_list = False
        if not line:
            flush()
            continue
        heading = re.match(r"^(#{1,3}) (.+)$", line)
        if want_contact and not heading:
            out.append('<p class="contact">%s</p>' % inline(line))
            want_contact = False
            continue
        want_contact = False
        role = re.match(r"^### (.+) · " + DATES + "$", line)
        company = re.match(r"^\*\*(.+?)\*\* · (.+) · " + DATES + "$", line)
        if role:
            flush()
            out.append('<p class="role"><strong>%s</strong> <span>%s</span></p>' % (inline(role[1]), html.escape(role[2])))
        elif company:
            flush()
            out.append('<p class="co"><em><strong>%s</strong> · %s</em> <span>%s</span></p>'
                       % (inline(company[1]), inline(company[2]), html.escape(company[3])))
        elif heading:
            flush()
            level = len(heading[1])
            out.append("<h%d>%s</h%d>" % (level, inline(heading[2]), level))
            want_contact = level == 1
        elif line.startswith("- "):
            flush()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>%s</li>" % inline(line[2:]))
        else:
            para.append(line)
    flush()
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("resume", "cover"):
        sys.exit(__doc__)
    kind, source, target = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]).resolve()
    body = to_html(source.read_text(encoding="utf-8"), kind)
    css = CSS + (COVER_CSS if kind == "cover" else "")
    page = '<!doctype html><html lang="en"><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (css, body)
    target.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page_path = Path(tmp) / "page.html"
        page_path.write_text(page, encoding="utf-8")
        command = [find_browser(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                   "--print-to-pdf=%s" % target, page_path.as_uri()]
        if hasattr(os, "geteuid") and os.geteuid() == 0:  # Chromium refuses its sandbox as root
            command.insert(1, "--no-sandbox")
        subprocess.run(command, check=True, capture_output=True, timeout=90)
    if not target.exists():
        sys.exit("The browser ran but wrote no PDF.")
    pages = len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", target.read_bytes()))
    limit = 1 if kind == "cover" else 2
    print("%s pages: %d%s" % (target, pages, "" if pages <= limit else " (over the usual %d)" % limit))


if __name__ == "__main__":
    main()
