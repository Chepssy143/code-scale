#!/usr/bin/env python3
"""Generate branded Code & Scale DOCX documents from Markdown templates."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent.parent
LOGO = ROOT / "assets" / "img" / "code-scale-logo-round-trs.png"
BUSINESS = ROOT / "business"

# Brand colors
NAVY = RGBColor(0x0F, 0x27, 0x44)
CORAL = RGBColor(0xFF, 0x4D, 0x6D)
GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT_GRAY = RGBColor(0x99, 0x99, 0x99)

AGENCY = {
    "name": "Code & Scale",
    "tagline": "Web Design & Development",
    "email": "hello@codeandscale.com",
    "phone": "(514) 555-0100",
    "website": "www.codeandscale.com",
    "address": "Montreal, QC, Canada",
    "founders": "Imane Ouahid & Sara Lachkar",
}


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)


def add_header_footer(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(0.9)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hp.clear()

    if LOGO.exists():
        run = hp.add_run()
        run.add_picture(str(LOGO), width=Inches(1.4))

    info = header.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = info.add_run(f"{AGENCY['name']}\n")
    r1.bold = True
    r1.font.size = Pt(11)
    r1.font.color.rgb = NAVY
    r2 = info.add_run(f"{AGENCY['tagline']}\n{AGENCY['email']} | {AGENCY['phone']}")
    r2.font.size = Pt(8)
    r2.font.color.rgb = GRAY

    # Header bottom border
    p_pr = hp._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:color"), "0F2744")
    p_bdr.append(bottom)
    p_pr.append(p_bdr)

    footer = section.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.clear()
    fr = fp.add_run(
        f"© {AGENCY['name']} — {AGENCY['website']} — Confidential"
    )
    fr.font.size = Pt(8)
    fr.font.color.rgb = LIGHT_GRAY


def add_title_block(doc: Document, title: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(title.replace("#", "").strip())
    run.bold = True
    run.font.size = Pt(22)
    run.font.color.rgb = NAVY
    doc.add_paragraph()


def parse_table_row(line: str) -> list[str]:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return cells


def is_table_separator(line: str) -> bool:
    return bool(re.match(r"^\|[\s\-:|]+\|$", line.strip()))


def add_table(doc: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"

    for i, row in enumerate(rows):
        for j, cell_text in enumerate(row):
            if j >= cols:
                break
            cell = table.rows[i].cells[j]
            cell.text = cell_text
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(9)
                    if i == 0:
                        run.bold = True
                        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            if i == 0:
                set_cell_shading(cell, "0F2744")


def add_rich_paragraph(doc: Document, text: str, style: str | None = None) -> None:
  p = doc.add_paragraph(style=style)
  parts = re.split(r"(\*\*.*?\*\*)", text)
  for part in parts:
    if part.startswith("**") and part.endswith("**"):
      run = p.add_run(part[2:-2])
      run.bold = True
    else:
      run = p.add_run(part)
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)


def markdown_to_docx(md_path: Path, docx_path: Path) -> None:
    content = md_path.read_text(encoding="utf-8")
    lines = content.splitlines()

    doc = Document()
    add_header_footer(doc)

    # Document title from first H1
    title = md_path.stem.replace("-", " ").title()
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
            break
    add_title_block(doc, title)

    i = 0
    table_buffer: list[list[str]] = []
    in_table = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            if in_table and table_buffer:
                add_table(doc, table_buffer)
                table_buffer = []
                in_table = False
            i += 1
            continue

        if stripped.startswith("|"):
            if is_table_separator(stripped):
                i += 1
                continue
            in_table = True
            table_buffer.append(parse_table_row(stripped))
            i += 1
            continue
        elif in_table:
            add_table(doc, table_buffer)
            table_buffer = []
            in_table = False

        if stripped.startswith("---"):
            doc.add_paragraph()
            i += 1
            continue

        if stripped.startswith("### "):
            p = doc.add_paragraph()
            run = p.add_run(stripped[4:])
            run.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = CORAL
            i += 1
            continue

        if stripped.startswith("## "):
            p = doc.add_paragraph()
            run = p.add_run(stripped[3:])
            run.bold = True
            run.font.size = Pt(13)
            run.font.color.rgb = NAVY
            i += 1
            continue

        if stripped.startswith("# "):
            i += 1
            continue

        if stripped.startswith("- [ ] ") or stripped.startswith("- [x] "):
            checked = "[x]" in stripped[:6].lower()
            text = stripped[6:]
            p = doc.add_paragraph(style="List Bullet")
            run = p.add_run(("☑ " if checked else "☐ ") + text)
            run.font.size = Pt(10)
            i += 1
            continue

        if stripped.startswith("- "):
            p = doc.add_paragraph(stripped[2:], style="List Bullet")
            for run in p.runs:
                run.font.size = Pt(10)
            i += 1
            continue

        if re.match(r"^\d+\.\s", stripped):
            text = re.sub(r"^\d+\.\s", "", stripped)
            p = doc.add_paragraph(text, style="List Number")
            for run in p.runs:
                run.font.size = Pt(10)
            i += 1
            continue

        add_rich_paragraph(doc, stripped)
        i += 1

    if table_buffer:
        add_table(doc, table_buffer)

    docx_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(docx_path))
    print(f"  OK {docx_path.relative_to(ROOT)}")


def collect_markdown_files() -> list[tuple[Path, Path]]:
    pairs: list[tuple[Path, Path]] = []

    for md in sorted(BUSINESS.rglob("*.md")):
        if md.name == "README.md":
            continue
        rel = md.relative_to(BUSINESS)
        out = BUSINESS / "docx" / rel.with_suffix(".docx")
        pairs.append((md, out))

    return pairs


def main() -> int:
    if not LOGO.exists():
        print(f"Logo not found: {LOGO}", file=sys.stderr)
        return 1

    print("Generating branded Code & Scale documents...\n")
    files = collect_markdown_files()
    if not files:
        print("No markdown files found.")
        return 1

    for md_path, docx_path in files:
        try:
            markdown_to_docx(md_path, docx_path)
        except Exception as exc:
            print(f"  FAIL {md_path.name}: {exc}", file=sys.stderr)

    print(f"\nDone — {len(files)} documents in business/docx/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
