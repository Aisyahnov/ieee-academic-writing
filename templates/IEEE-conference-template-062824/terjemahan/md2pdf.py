"""Konverter Markdown sederhana ke PDF memakai ReportLab.

Mendukung heading (#..####), paragraf, bullet (- ), daftar bernomor,
blok kode ```...```, dan tabel Markdown. Dipakai untuk menghasilkan PDF
terjemahan dokumentasi template IEEEtran.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def inline(text: str) -> str:
    # Lindungi escape Markdown sebelum tanda baca diproses sebagai markup.
    text = text.replace("\\\\", "\u0001").replace("\\*", "\u0002")
    text = html.escape(text, quote=False)
    pattern = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*\n]+\*)")

    def repl(match: re.Match[str]) -> str:
        token = match.group(0)
        if token.startswith("`") and token.endswith("`"):
            return f'<font face="Courier" size="8.4">{token[1:-1]}</font>'
        if token.startswith("**") and token.endswith("**"):
            return f"<b>{token[2:-2]}</b>"
        if token.startswith("*") and token.endswith("*"):
            return f"<i>{token[1:-1]}</i>"
        return token

    result = pattern.sub(repl, text)
    return result.replace("\u0001", "\\").replace("\u0002", "*")


def make_styles():
    base = getSampleStyleSheet()
    ink = colors.HexColor("#1a1a1a")
    return {
        "title": ParagraphStyle("t", parent=base["Title"], fontName="Helvetica-Bold", fontSize=19, leading=24, spaceAfter=10, textColor=ink),
        "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=14, leading=18, spaceBefore=14, spaceAfter=6, textColor=ink),
        "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=11.5, leading=15, spaceBefore=10, spaceAfter=4, textColor=ink),
        "h4": ParagraphStyle("h4", fontName="Helvetica-BoldOblique", fontSize=10, leading=13, spaceBefore=8, spaceAfter=3, textColor=ink),
        "body": ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, leading=15, alignment=TA_JUSTIFY, spaceAfter=6, textColor=ink),
        "bullet": ParagraphStyle("bu", fontName="Helvetica", fontSize=9.5, leading=14, leftIndent=12, bulletIndent=3, spaceAfter=3, textColor=ink),
        "num": ParagraphStyle("nu", fontName="Helvetica", fontSize=9.5, leading=14, leftIndent=14, bulletIndent=2, spaceAfter=3, textColor=ink),
        "code": ParagraphStyle("co", fontName="Courier", fontSize=7.6, leading=9.6, textColor=colors.HexColor("#20252b"), backColor=colors.HexColor("#f2f4f6"), borderPadding=5, leftIndent=4, spaceBefore=4, spaceAfter=7),
        "caption": ParagraphStyle("ca", fontName="Helvetica-Oblique", fontSize=8.5, leading=12, textColor=colors.HexColor("#4a4a4a"), spaceAfter=6),
        "cell": ParagraphStyle("ce", fontName="Helvetica", fontSize=7.8, leading=10),
        "cellh": ParagraphStyle("ceh", fontName="Helvetica-Bold", fontSize=7.8, leading=10, textColor=colors.white),
    }


def parse_table(lines: list[str], styles) -> Table:
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in lines]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{3,}:?", c or "") for c in r)]
    data = []
    for i, row in enumerate(rows):
        data.append([Paragraph(inline(c), styles["cellh" if i == 0 else "cell"]) for c in row])
    ncols = max(len(r) for r in data)
    for r in data:
        while len(r) < ncols:
            r.append(Paragraph("", styles["cell"]))
    widths = [170 * mm / ncols] * ncols
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2b5d6b")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa7ad")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def convert(md_path: Path, pdf_path: Path) -> None:
    styles = make_styles()
    lines = md_path.read_text(encoding="utf-8").splitlines()
    story = []
    i = 0
    buf: list[str] = []

    def flush() -> None:
        if not buf:
            return
        text = " ".join(x.strip() for x in buf if x.strip())
        if text:
            story.append(Paragraph(inline(text), styles["body"]))
        buf.clear()

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            flush()
            i += 1
            code: list[str] = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            story.append(Preformatted("\n".join(code), styles["code"]))
            continue
        if line.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            flush()
            tbl: list[str] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl.append(lines[i])
                i += 1
            story.append(parse_table(tbl, styles))
            story.append(Spacer(1, 4))
            continue
        if line.startswith("---"):
            flush()
            story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#9aa7ad")))
            story.append(Spacer(1, 5))
            i += 1
            continue
        if line.startswith("<<<PAGEBREAK>>>"):
            flush()
            story.append(PageBreak())
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            flush()
            level = len(m.group(1))
            if level == 1:
                story.append(Paragraph(inline(m.group(2)), styles["title"]))
            elif level == 2:
                story.append(Paragraph(inline(m.group(2)), styles["h2"]))
            elif level == 3:
                story.append(Paragraph(inline(m.group(2)), styles["h3"]))
            else:
                story.append(Paragraph(inline(m.group(2)), styles["h4"]))
            i += 1
            continue
        m = re.match(r"^\s*-\s+(.*)$", line)
        if m:
            flush()
            story.append(Paragraph(inline(m.group(1)), styles["bullet"], bulletText="•"))
            i += 1
            continue
        m = re.match(r"^\s*(\d+)\.\s+(.*)$", line)
        if m:
            flush()
            story.append(Paragraph(inline(m.group(2)), styles["num"], bulletText=f"{m.group(1)}."))
            i += 1
            continue
        if not line.strip():
            flush()
            i += 1
            continue
        buf.append(line)
        i += 1
    flush()

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(20 * mm, 12 * mm, "Terjemahan bahasa Indonesia — dokumentasi template IEEEtran")
        canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"Halaman {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(
        str(pdf_path), pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=18 * mm, bottomMargin=18 * mm,
        title=md_path.stem, author="Terjemahan dokumentasi IEEEtran",
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"OK: {pdf_path.name} ({len(story)} blok)")


if __name__ == "__main__":
    convert(Path(sys.argv[1]), Path(sys.argv[2]))
