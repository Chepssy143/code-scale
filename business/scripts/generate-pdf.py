#!/usr/bin/env python3
"""Generate branded Code & Scale PDF documents from Markdown templates."""

from __future__ import annotations

import base64
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
LOGO = ROOT / "assets" / "img" / "code-scale-logo-round-trs.png"
BUSINESS = ROOT / "business"

AGENCY = {
    "name": "Code & Scale",
    "tagline": "Web Design & Development",
    "email": "hello@codeandscale.com",
    "phone": "(514) 555-0100",
    "website": "www.codeandscale.com",
}


def logo_data_uri() -> str:
    if not LOGO.exists():
        return ""
    b64 = base64.b64encode(LOGO.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def md_to_html(md: str, title: str) -> str:
    lines = md.splitlines()
    body: list[str] = []
    in_table = False
    table_rows: list[list[str]] = []

    def flush_table() -> None:
        nonlocal table_rows, in_table
        if not table_rows:
            return
        body.append('<table>')
        for i, row in enumerate(table_rows):
            tag = 'th' if i == 0 else 'td'
            cells = ''.join(f'<{tag}>{c}</{tag}>' for c in row)
            body.append(f'<tr>{cells}</tr>')
        body.append('</table>')
        table_rows = []
        in_table = False

    for line in lines:
        s = line.strip()
        if not s:
            flush_table()
            continue
        if s.startswith('|'):
            if re.match(r'^\|[\s\-:|]+\|$', s):
                continue
            in_table = True
            cells = [c.strip() for c in s.strip('|').split('|')]
            table_rows.append(cells)
            continue
        flush_table()

        if s.startswith('---'):
            body.append('<hr>')
        elif s.startswith('### '):
            body.append(f'<h3>{s[4:]}</h3>')
        elif s.startswith('## '):
            body.append(f'<h2>{s[3:]}</h2>')
        elif s.startswith('# '):
            pass
        elif s.startswith('- [ ] ') or s.startswith('- [x] '):
            checked = 'x' in s[:6].lower()
            text = s[6:]
            mark = '&#9745;' if checked else '&#9744;'
            body.append(f'<p class="check">{mark} {text}</p>')
        elif s.startswith('- '):
            body.append(f'<li>{s[2:]}</li>')
        else:
            s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
            body.append(f'<p>{s}</p>')

    flush_table()
    html_body = '\n'.join(body)
    html_body = re.sub(r'(<li>.*?</li>)', r'<ul>\1</ul>', html_body, flags=re.DOTALL)
    html_body = html_body.replace('</ul>\n<ul>', '')

    logo = logo_data_uri()
    logo_img = f'<img src="{logo}" alt="Code & Scale" class="logo">' if logo else ''

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<style>
  @page {{ margin: 0.75in 0.85in; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: 'Segoe UI', Calibri, Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.55;
    color: #222;
    margin: 0;
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 3px solid #0F2744;
    padding-bottom: 14px;
    margin-bottom: 28px;
  }}
  .logo {{ height: 52px; width: auto; }}
  .brand-info {{ text-align: right; font-size: 9pt; color: #555; }}
  .brand-info strong {{ display: block; font-size: 12pt; color: #0F2744; }}
  h1.doc-title {{
    font-size: 22pt;
    color: #0F2744;
    margin: 0 0 20px;
    font-weight: 700;
  }}
  h2 {{ font-size: 13pt; color: #0F2744; margin: 22px 0 8px; }}
  h3 {{ font-size: 11pt; color: #FF4D6D; margin: 16px 0 6px; }}
  p {{ margin: 0 0 8px; }}
  hr {{ border: none; border-top: 1px solid #ddd; margin: 18px 0; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0 16px;
    font-size: 9.5pt;
  }}
  th {{
    background: #0F2744;
    color: #fff;
    padding: 8px 10px;
    text-align: left;
    font-weight: 600;
  }}
  td {{
    border: 1px solid #ddd;
    padding: 7px 10px;
  }}
  tr:nth-child(even) td {{ background: #f8f9fb; }}
  ul {{ margin: 6px 0 10px 18px; padding: 0; }}
  li {{ margin-bottom: 4px; }}
  .check {{ margin-left: 4px; }}
  .footer {{
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 8pt;
    color: #999;
    border-top: 1px solid #eee;
    padding-top: 8px;
  }}
</style>
</head>
<body>
  <div class="header">
    {logo_img}
    <div class="brand-info">
      <strong>{AGENCY['name']}</strong>
      {AGENCY['tagline']}<br>
      {AGENCY['email']} | {AGENCY['phone']}
    </div>
  </div>
  <h1 class="doc-title">{title}</h1>
  {html_body}
  <div class="footer">© {AGENCY['name']} — {AGENCY['website']} — Confidential</div>
</body>
</html>"""


def collect_files() -> list[tuple[Path, Path]]:
    pairs = []
    for md in sorted(BUSINESS.rglob("*.md")):
        if md.name == "README.md":
            continue
        rel = md.relative_to(BUSINESS)
        out = BUSINESS / "pdf" / rel.with_suffix(".pdf")
        pairs.append((md, out))
    return pairs


def main() -> int:
    try:
        from xhtml2pdf import pisa
    except ImportError:
        print("Installing xhtml2pdf...", file=sys.stderr)
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "xhtml2pdf", "-q"])
        from xhtml2pdf import pisa

    files = collect_files()
    print("Generating branded PDF documents...\n")

    for md_path, pdf_path in files:
        md = md_path.read_text(encoding="utf-8")
        title = md_path.stem.replace("-", " ").title()
        for line in md.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        html = md_to_html(md, title)
        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        with open(pdf_path, "wb") as pdf_file:
            status = pisa.CreatePDF(html, dest=pdf_file, encoding="utf-8")
        if status.err:
            print(f"  FAIL {md_path.name}", file=sys.stderr)
        else:
            print(f"  OK {pdf_path.relative_to(ROOT)}")

    print(f"\nDone - {len(files)} PDFs in business/pdf/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
