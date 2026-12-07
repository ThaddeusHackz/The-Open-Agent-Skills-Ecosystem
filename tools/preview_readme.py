#!/usr/bin/env python3
"""Render README.md (and the AI atlas) into a GitHub-lookalike preview page.

Optional convenience for local review — the Markdown itself is the deliverable.

    python3 tools/preview_readme.py           # writes docs/preview.html
    python3 tools/serve_preview.py            # optional local server
"""
from __future__ import annotations

import html
import os
import re

import markdown

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "docs", "preview.html")

CSS = """
:root{
  --bg:#0d1117; --panel:#0d1117; --fg:#e6edf3; --muted:#8b949e; --border:#30363d;
  --link:#4493f8; --code:#161b22; --accent:#22d3ee;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:
    radial-gradient(900px 420px at 82% -6%, #1a10306b 0%, transparent 60%),
    radial-gradient(800px 420px at 4% 8%, #0c2a2f57 0%, transparent 60%),
    var(--bg);
  color:var(--fg);
  font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Noto Sans,Helvetica,Arial,sans-serif,
       "Apple Color Emoji","Segoe UI Emoji";
  -webkit-font-smoothing:antialiased;
}
.shell{max-width:1012px;margin:0 auto;padding:32px 24px 120px}
.filebar{
  display:flex;align-items:center;gap:10px;max-width:1012px;margin:0 auto;
  padding:14px 24px;border-bottom:1px solid var(--border);
  font-size:13px;color:var(--muted);
}
.filebar .dot{width:11px;height:11px;border-radius:50%}
.filebar strong{color:var(--fg);font-weight:600}
.badge-beta{
  border:1px solid #1f6feb;color:#4493f8;border-radius:999px;
  padding:1px 8px;font-size:11px;margin-left:6px
}
.markdown-body h1,.markdown-body h2,.markdown-body h3{
  font-weight:700;letter-spacing:-.02em;margin:34px 0 14px;line-height:1.25;
  scroll-margin-top:24px;
}
.markdown-body h1{font-size:2.15em;background:linear-gradient(92deg,#5eead4,#38bdf8,#a78bfa,#f472b6);
  -webkit-background-clip:text;background-clip:text;color:transparent;padding-bottom:.25em;
  border-bottom:1px solid var(--border)}
.markdown-body h2{font-size:1.6em;border-bottom:1px solid var(--border);padding-bottom:.3em}
.markdown-body h3{font-size:1.2em}
.markdown-body p{margin:0 0 16px}
.markdown-body a{color:var(--link);text-decoration:none}
.markdown-body a:hover{text-decoration:underline}
.markdown-body img{max-width:100%;vertical-align:middle;border-radius:10px}
.markdown-body hr{border:0;border-top:1px solid var(--border);margin:34px 0}
.markdown-body code{
  background:#ffffff14;padding:.2em .42em;border-radius:6px;font-size:85%;
  font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
}
.markdown-body pre{
  background:var(--code);border:1px solid var(--border);border-radius:10px;
  padding:16px 18px;overflow:auto;font-size:13.2px;line-height:1.55;
}
.markdown-body pre code{background:none;padding:0;font-size:100%}
.markdown-body table{
  border-collapse:collapse;width:100%;margin:0 0 18px;display:block;overflow:auto;font-size:14.5px;
}
.markdown-body table th,.markdown-body table td{
  border:1px solid var(--border);padding:7px 13px;text-align:left;
}
.markdown-body table th{background:#161b22;font-weight:600;white-space:nowrap}
.markdown-body table tr:nth-child(2n){background:#0f141a}
.markdown-body blockquote{
  margin:0 0 18px;padding:2px 18px;color:var(--muted);
  border-left:3px solid #3d444d;background:#ffffff05;border-radius:0 8px 8px 0;
}
.markdown-body details{
  border:1px solid var(--border);border-radius:10px;padding:10px 16px;margin:0 0 14px;
  background:#0b0f14;
}
.markdown-body summary{cursor:pointer;font-weight:600}
.markdown-body summary::marker{color:var(--accent)}
.markdown-body ul,.markdown-body ol{padding-left:1.9em;margin:0 0 16px}
.markdown-body li{margin:.3em 0}
.markdown-body div[align="center"]{margin:6px 0 22px}
.markdown-body div[align="center"] img{display:inline-block;margin:4px 3px}
.markdown-body div[align="center"] table{display:inline-table;width:auto}
.markdown-body div[align="center"] td{border:0;background:none!important;padding:4px}
.markdown-body div[align="center"] td img{width:220px}
.markdown-body sub{color:var(--muted);font-size:78%}
.hero-note{
  max-width:1012px;margin:18px auto 0;padding:10px 16px;border:1px solid #1f6feb33;
  background:#1f6feb12;border-radius:10px;color:#9ecbff;font-size:13px;
}
nav.toc{
  border:1px solid var(--border);border-radius:12px;padding:16px 20px;margin:0 0 26px;
  background:#0b0f14;
}
nav.toc b{display:block;margin-bottom:8px;font-size:13px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--muted)}
nav.toc a{margin-right:16px;font-size:14px}
"""

# Rewrite relative links/images so the preview can resolve them from docs/
def rewrite(html_text: str) -> str:
    html_text = html_text.replace('src="docs/assets/', 'src="assets/')
    html_text = html_text.replace('href="docs/AI-ATLAS.md"', 'href="AI-ATLAS.md"')
    html_text = html_text.replace('href="docs/REPO-SCAN.json"', 'href="REPO-SCAN.json"')
    return html_text


TOC = {
    "install-all-62104-skills-in-one-command": "Install",
    "every-agent-that-can-read-these-skills": "Agents",
    "the-numbers": "Numbers",
    "what-is-actually-inside": "Layout",
    "the-ai-agent-atlas": "AI Atlas",
    "how-we-got-here-2020-2026": "Timeline",
    "security-a-skill-is-executable-trust": "Security",
}


def main() -> None:
    src = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
    body = markdown.markdown(
        src,
        extensions=["tables", "fenced_code", "toc", "attr_list", "md_in_html", "sane_lists"],
    )
    body = rewrite(body)

    atlas_path = os.path.join(REPO, "docs", "AI-ATLAS.md")
    atlas_note = ""
    if os.path.exists(atlas_path):
        atlas_note = ('<p style="color:#8b949e;font-size:14px">The full atlas is a '
                      'rendered file: open <code>docs/AI-ATLAS.md</code> '
                      '(433 lines, 165 products).</p>')

    page = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>The Open Agent Skills Ecosystem — README preview</title>
<style>{CSS}</style>
</head><body>
<div class="filebar">
  <span class="dot" style="background:#ff5f57"></span>
  <span class="dot" style="background:#febc2e"></span>
  <span class="dot" style="background:#28c840"></span>
  <span style="margin-left:8px">ThaddeusHackz / The-Open-Agent-Skills-Ecosystem</span>
  <strong>README.md</strong>
  <span class="badge-beta">preview</span>
</div>
<div class="shell">
  <nav class="toc"><b>Jump to</b>
    {''.join(f'<a href="#{k}">{v}</a>' for k, v in TOC.items())}
  </nav>
  <article class="markdown-body">
  {body}
  </article>
</div>
</body></html>"""

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(page)
    print(f"wrote {os.path.relpath(OUT, REPO)} ({len(page):,} bytes)")


if __name__ == "__main__":
    main()
