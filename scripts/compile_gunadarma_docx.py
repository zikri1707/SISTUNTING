import docx
from docx.shared import Cm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import re
import os

def create_gunadarma_docx():
    doc = docx.Document()
    
    # 1. Page setup: A4 & Margins 4-4-3-3
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(4.0)
    section.left_margin = Cm(4.0)
    section.bottom_margin = Cm(3.0)
    section.right_margin = Cm(3.0)
    
    # Read gunadarma_doc.md
    with open(r'c:\xampp\src\SKRIPSI\gunadarma_doc.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Helper to style a run
    def format_run(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color=None):
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
        if color:
            run.font.color.rgb = color
            
    # Helper to add styled heading
    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, size_pt=14, bold=True)
        return p

    def add_subheading_1(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, size_pt=12, bold=True)
        return p

    def add_subheading_2(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, size_pt=12, bold=True)
        return p

    def add_body_p(text, indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        if indent:
            p.paragraph_format.first_line_indent = Cm(1.0)
        
        # Parse bold & italic markdown tokens: **bold**, *italic*
        tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith('**') and tok.endswith('**'):
                r = p.add_run(tok[2:-2])
                format_run(r, bold=True)
            elif tok.startswith('*') and tok.endswith('*'):
                r = p.add_run(tok[1:-1])
                format_run(r, italic=True)
            else:
                r = p.add_run(tok)
                format_run(r)
        return p

    # Split into lines
    lines = content.split('\n')
    i = 0
    in_table = False
    table_rows = []

    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            i += 1
            continue

        # Check Table
        if line.startswith('|') and '|' in line[1:]:
            table_rows.append(line)
            i += 1
            # Check if table continues
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_rows.append(lines[i].strip())
                i += 1
            
            # Render table
            if len(table_rows) >= 3:
                # Add table caption
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap.paragraph_format.space_before = Pt(12)
                p_cap.paragraph_format.space_after = Pt(6)
                p_cap.paragraph_format.keep_with_next = True
                r = p_cap.add_run("Tabel 3.1. Variabel Prediktor Masukan dan Target Klasifikasi")
                format_run(r, size_pt=11, bold=True)

                # Parse rows
                header_cells = [c.strip() for c in table_rows[0].split('|')[1:-1]]
                data_rows = []
                for r_idx in range(2, len(table_rows)):
                    data_rows.append([c.strip() for c in table_rows[r_idx].split('|')[1:-1]])
                
                table = doc.add_table(rows=len(data_rows) + 1, cols=len(header_cells))
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                
                # Header row
                for col_idx, h_text in enumerate(header_cells):
                    cell = table.cell(0, col_idx)
                    cell.text = h_text.replace('**', '')
                    for p in cell.paragraphs:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p.paragraph_format.space_after = Pt(2)
                        p.paragraph_format.space_before = Pt(2)
                        for r in p.runs:
                            format_run(r, size_pt=10, bold=True)
                    # Shading header light gray
                    shd = parse_xml(r'<w:shd {} w:fill="F2F2F2"/>'.format(nsdecls('w')))
                    cell._tc.get_or_add_tcPr().append(shd)

                # Data rows
                for row_idx, r_data in enumerate(data_rows):
                    for col_idx, d_text in enumerate(r_data):
                        if col_idx < len(header_cells):
                            cell = table.cell(row_idx + 1, col_idx)
                            cell.text = d_text.replace('**', '').replace('*', '')
                            for p in cell.paragraphs:
                                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
                                p.paragraph_format.space_after = Pt(2)
                                p.paragraph_format.space_before = Pt(2)
                                p.paragraph_format.line_spacing = 1.15
                                for r in p.runs:
                                    format_run(r, size_pt=9.5)
                
                # Borders
                for row in table.rows:
                    for cell in row.cells:
                        tcPr = cell._tc.get_or_add_tcPr()
                        borders = parse_xml(
                            r'<w:tcBorders {}><w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
                            r'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
                            r'<w:left w:val="none"/><w:right w:val="none"/></w:tcBorders>'.format(nsdecls('w'))
                        )
                        tcPr.append(borders)
                
                # Space after table
                p_after = doc.add_paragraph()
                p_after.paragraph_format.space_before = Pt(6)
                p_after.paragraph_format.space_after = Pt(6)

            table_rows = []
            continue

        # Check Chapter Headings (1. PENDAHULUAN, 2. TINJAUAN PUSTAKA, 3. METODE PENELITIAN, DAFTAR PUSTAKA)
        if line in ["1. PENDAHULUAN", "2. TINJAUAN PUSTAKA", "3. METODE PENELITIAN", "DAFTAR PUSTAKA", "## DAFTAR PUSTAKA"]:
            title_text = line.replace("## ", "")
            if title_text != "1. PENDAHULUAN":
                doc.add_page_break()
            add_chapter_title(title_text)
            i += 1
            continue

        # Check Subheadings Level 1 (e.g. ### 1.1 Latar Belakang or 1.1 Latar Belakang)
        sub1_match = re.match(r'^(?:###\s*)?([1-3]\.[0-9]+)\s+(.+)$', line)
        if sub1_match:
            num = sub1_match.group(1)
            title = sub1_match.group(2).replace('**', '')
            add_subheading_1(f"{num} {title}")
            i += 1
            continue

        # Check Subheadings Level 2 (e.g. #### 2.4.1 ... or 2.4.1 ...)
        sub2_match = re.match(r'^(?:####\s*)?([1-3]\.[0-9]+\.[0-9]+)\s+(.+)$', line)
        if sub2_match:
            num = sub2_match.group(1)
            title = sub2_match.group(2).replace('**', '')
            add_subheading_2(f"{num} {title}")
            i += 1
            continue

        # Check Gambar insertion trigger
        if "Keterkaitan antar-tahap penelitian disajikan secara sistematis dalam diagram alir berikut" in line:
            add_body_p(line)
            # Insert image
            img_path = r'c:\xampp\src\SKRIPSI\gambar\kerangka_kerja_flowchart.png'
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(12)
                p_img.paragraph_format.space_after = Pt(6)
                run_img = p_img.add_run()
                run_img.add_picture(img_path, width=Inches(4.5))

                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap.paragraph_format.space_before = Pt(4)
                p_cap.paragraph_format.space_after = Pt(14)
                p_cap.paragraph_format.keep_with_next = True
                r_cap = p_cap.add_run("Gambar 3.1. Diagram Alir Kerangka Kerja Penelitian")
                format_run(r_cap, size_pt=11, bold=True)
            i += 1
            continue

        # Check Bibliography entries
        bib_match = re.match(r'^\[(\d+)\]\s+(.+)$', line)
        if bib_match:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.first_line_indent = Cm(-0.8)
            r = p.add_run(line)
            format_run(r, size_pt=12)
            i += 1
            continue

        # List items (1. ..., - ...)
        list_match = re.match(r'^(?:[0-9]+\.|\-|\*)\s+(.+)$', line)
        if list_match:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Cm(0.8)
            
            bullet_text = line
            # Parse formatting
            tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*)', bullet_text)
            for tok in tokens:
                if not tok:
                    continue
                if tok.startswith('**') and tok.endswith('**'):
                    r = p.add_run(tok[2:-2])
                    format_run(r, bold=True)
                elif tok.startswith('*') and tok.endswith('*'):
                    r = p.add_run(tok[1:-1])
                    format_run(r, italic=True)
                else:
                    r = p.add_run(tok)
                    format_run(r)
            i += 1
            continue

        # Normal body paragraph
        add_body_p(line)
        i += 1

    out_file = r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx'
    doc.save(out_file)
    print("Successfully built professional Gunadarma docx file:", out_file)

if __name__ == "__main__":
    create_gunadarma_docx()
