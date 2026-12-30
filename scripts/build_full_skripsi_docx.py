"""
Build Complete Gunadarma Skripsi DOCX (Cover + Bab 1 - Bab 5 + Daftar Pustaka)
Follows Gunadarma FIKTI Sistem Informasi standard:
- Paper: A4 (21.0 x 29.7 cm), Margins: Top 4 cm, Left 4 cm, Bottom 3 cm, Right 3 cm
- Font: Times New Roman 12 pt body, 14 pt bold center Chapter titles, 12 pt bold Subheadings
- Line spacing: 1.5, First-line indent: 1.0 cm, Justified body text
- Embeds all PNG diagrams (CRISP-DM, UML Use Case, UI Mockup) cleanly
- Renders all Markdown tables with bold gray (#F2F2F2) headers and clean 0.5pt borders
"""
import os
import re
import docx
from docx.shared import Cm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn


BASE_DIR = r"c:\xampp\src\SKRIPSI"
OUT_DOCX = os.path.join(BASE_DIR, "Skripsi_Lengkap_Bab1-5_Final.docx")


def clean_latex_math(text: str) -> str:
    """Convert inline LaTeX math into clean Unicode academic notation for Word."""
    text = text.replace(r"\text{-score}", "-score")
    text = text.replace(r"\text{score}", "score")
    text = text.replace(r"\text{ideal}", "ideal")
    text = text.replace(r"\text{ukur}", "ukur")
    text = text.replace(r"\text{umur}", "umur")
    text = text.replace(r"\text{TB}", "TB")
    text = text.replace(r"\text{BB}", "BB")
    text = text.replace(r"\text{Mean}", "Mean")
    text = text.replace(r"\text{SD}", "SD")
    text = text.replace(r"\text{df}", "df")
    text = text.replace(r"\text{minoritas}", "minoritas")
    text = text.replace(r"\text{neighbors}", "neighbors")
    text = text.replace(r"\text{train}", "train")
    text = text.replace(r"\text{meta}", "meta")
    text = text.replace(r"\text{macro}", "macro")
    text = text.replace(r"\operatorname{median}", "median")
    text = text.replace(r"\operatorname{argmax}", "argmax")
    text = text.replace(r"\times", "×")
    text = text.replace(r"\pm", "±")
    text = text.replace(r"\le", "≤")
    text = text.replace(r"\ge", "≥")
    text = text.replace(r"\alpha", "α")
    text = text.replace(r"\chi^2", "χ²")
    text = text.replace(r"\mu", "μ")
    text = text.replace(r"\sigma", "σ")
    text = text.replace(r"{,}", ",")
    text = text.replace("$", "")
    text = text.replace("\\,", " ")
    text = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", r"(\1) / (\2)", text)
    return text.strip()


def set_cell_shading(cell, fill_hex: str):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="888888"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="888888"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)


def format_run(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic


def add_rich_runs(p, text: str, size_pt=12, base_bold=False):
    text = clean_latex_math(text)
    tokens = re.split(r"(\*\*.*?\*\*|\*[^*]+?\*|`[^`]+?`)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2])
            format_run(r, size_pt=size_pt, bold=True)
        elif tok.startswith("*") and tok.endswith("*"):
            r = p.add_run(tok[1:-1])
            format_run(r, size_pt=size_pt, bold=base_bold, italic=True)
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1])
            format_run(r, font_name="Courier New", size_pt=max(9, size_pt - 1), bold=base_bold)
        else:
            r = p.add_run(tok)
            format_run(r, size_pt=size_pt, bold=base_bold)


def add_cover_page(doc):
    def add_centered(text, size=14, bold=True, space_after=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(text)
        format_run(r, size_pt=size, bold=bold)
        return p

    add_centered("UNIVERSITAS GUNADARMA", size=14, bold=True, space_after=2)
    add_centered("FAKULTAS ILMU KOMPUTER DAN TEKNOLOGI INFORMASI", size=13, bold=True, space_after=24)

    logo_path = os.path.join(BASE_DIR, "gambar", "logo_gunadarma.png")
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_after = Pt(24)
        p_logo.add_run().add_picture(logo_path, width=Cm(4.5))

    add_centered("SKRIPSI", size=14, bold=True, space_after=18)
    add_centered(
        "KLASIFIKASI STATUS GIZI DAN DETEKSI DINI RISIKO STUNTING PADA BALITA\n"
        "MENGGUNAKAN METODE STACKING ENSEMBLE LEARNING (RANDOM FOREST DAN XGBOOST)\n"
        "BERBASIS SMOTE-NC",
        size=14, bold=True, space_after=36
    )
    add_centered("Disusun Oleh :", size=12, bold=False, space_after=4)
    add_centered("[Nama Lengkap Mahasiswa]\n[NPM Mahasiswa]\nProgram Studi Sistem Informasi", size=12, bold=True, space_after=36)
    add_centered(
        "Diajukan Guna Melengkapi Sebagian Syarat\nDalam Mencapai Gelar Sarjana Strata Satu (S1)",
        size=12, bold=False, space_after=36
    )
    add_centered("JAKARTA\n2026", size=14, bold=True, space_after=0)
    doc.add_page_break()


def render_markdown_chapter(doc, md_path: str, chapter_prefix: str = ""):
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i].rstrip("\r\n")
        line = raw.strip()

        if not line or line in ("---", "***", "___"):
            i += 1
            continue

        # Image: ![alt](path)
        m_img = re.match(r"^!\[(.*?)\]\((.*?)\)$", line)
        if m_img:
            alt_text, rel_path = m_img.group(1), m_img.group(2)
            img_path = os.path.normpath(os.path.join(os.path.dirname(md_path), rel_path))
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(8)
                p_img.paragraph_format.space_after = Pt(4)
                p_img.add_run().add_picture(img_path, width=Cm(13.5))

                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap.paragraph_format.space_after = Pt(10)
                r_cap = p_cap.add_run(alt_text)
                format_run(r_cap, size_pt=10, italic=True)
            i += 1
            continue

        # Chapter H1: # BAB ... or # PENDAHULUAN
        if line.startswith("# "):
            title1 = line[2:].strip()
            if i + 1 < n and lines[i + 1].strip() and not lines[i + 1].strip().startswith("#"):
                # e.g. # BAB III followed by METODOLOGI PENELITIAN
                next_l = lines[i + 1].strip()
                if next_l.isupper():
                    title1 = f"{title1}\n{next_l}"
                    i += 1
            elif chapter_prefix and not title1.startswith("BAB"):
                title1 = f"{chapter_prefix}\n{title1}"
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(14)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(title1)
            format_run(r, size_pt=14, bold=True)
            i += 1
            continue

        # Heading 2: ## ...
        if line.startswith("## "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            add_rich_runs(p, line[3:].strip(), size_pt=12, base_bold=True)
            i += 1
            continue

        # Heading 3: ### ...
        if line.startswith("### "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            add_rich_runs(p, line[4:].strip(), size_pt=12, base_bold=True)
            i += 1
            continue

        # Heading 4: #### ...
        if line.startswith("#### "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            add_rich_runs(p, line[5:].strip(), size_pt=12, base_bold=True)
            i += 1
            continue

        # Table block
        if line.startswith("|") and line.endswith("|"):
            t_lines = []
            while i < n and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                t_lines.append(lines[i].strip())
                i += 1
            if len(t_lines) >= 3:
                headers = [c.strip() for c in t_lines[0].strip("|").split("|")]
                rows = []
                for rl in t_lines[2:]:
                    cells = [c.strip() for c in rl.strip("|").split("|")]
                    while len(cells) < len(headers):
                        cells.append("—")
                    rows.append(cells[:len(headers)])

                table = doc.add_table(rows=1 + len(rows), cols=len(headers))
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                set_table_borders(table)

                for c_idx, h_text in enumerate(headers):
                    cell = table.rows[0].cells[c_idx]
                    set_cell_shading(cell, "F2F2F2")
                    p_c = cell.paragraphs[0]
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_c.paragraph_format.space_before = Pt(2)
                    p_c.paragraph_format.space_after = Pt(2)
                    add_rich_runs(p_c, h_text, size_pt=10, base_bold=True)

                for r_idx, r_data in enumerate(rows):
                    for c_idx, c_text in enumerate(r_data):
                        cell = table.rows[r_idx + 1].cells[c_idx]
                        p_c = cell.paragraphs[0]
                        p_c.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
                        p_c.paragraph_format.space_before = Pt(2)
                        p_c.paragraph_format.space_after = Pt(2)
                        add_rich_runs(p_c, c_text, size_pt=10, base_bold=False)

                sp = doc.add_paragraph()
                sp.paragraph_format.space_after = Pt(4)
            continue

        # Display math block $$ ... $$
        if line.startswith("$$"):
            math_buf = [line.strip("$")]
            if not line.endswith("$$") or len(line) <= 2:
                i += 1
                while i < n and not lines[i].strip().endswith("$$"):
                    math_buf.append(lines[i].strip())
                    i += 1
                if i < n:
                    math_buf.append(lines[i].strip().strip("$"))
            p_m = doc.add_paragraph()
            p_m.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_m.paragraph_format.space_before = Pt(4)
            p_m.paragraph_format.space_after = Pt(6)
            r_m = p_m.add_run(clean_latex_math(" ".join(math_buf)))
            format_run(r_m, size_pt=11, italic=True)
            i += 1
            continue

        # Bullet / Numbered list
        if line.startswith("* ") or line.startswith("- ") or re.match(r"^\d+\.\s+", line):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.left_indent = Cm(0.75)
            txt = "• " + line[2:].strip() if (line.startswith("* ") or line.startswith("- ")) else line
            add_rich_runs(p, txt, size_pt=12)
            i += 1
            continue

        # Table Title bold line: **Tabel ...**
        if line.startswith("**Tabel ") and line.endswith("**"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            add_rich_runs(p, line, size_pt=11, base_bold=True)
            i += 1
            continue

        # Standard body paragraph
        para_buf = [line]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith("#") or nxt.startswith("|") or nxt.startswith("![")
                or nxt.startswith("* ") or nxt.startswith("- ") or nxt.startswith("$$")
                or nxt in ("---", "***", "___") or re.match(r"^\d+\.\s+", nxt)):
                break
            para_buf.append(nxt)
            i += 1
        full_p = " ".join(para_buf)
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.first_line_indent = Cm(1.0)
        add_rich_runs(p, full_p, size_pt=12)


def main():
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(4.0)
    sec.left_margin = Cm(4.0)
    sec.bottom_margin = Cm(3.0)
    sec.right_margin = Cm(3.0)

    add_cover_page(doc)

    chapters = [
        ("bab1-pendahuluan.md", "BAB I"),
        ("bab2-tinjauan-pustaka.md", "BAB II"),
        ("bab3-metodologi.md", "BAB III"),
        ("bab4-hasil-dan-pembahasan.md", "BAB IV"),
        ("bab5-penutup.md", "BAB V"),
    ]
    for idx, (fname, prefix) in enumerate(chapters):
        fpath = os.path.join(BASE_DIR, "chapters", fname)
        render_markdown_chapter(doc, fpath, chapter_prefix=prefix)
        if idx < len(chapters) - 1:
            doc.add_page_break()

    doc.save(OUT_DOCX)
    print("Successfully built complete Gunadarma Skripsi DOCX:", OUT_DOCX)


if __name__ == "__main__":
    main()
