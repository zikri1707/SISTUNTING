import re
import json

def clean_text(text):
    # Replace markdown bold / italic
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    # Replace math markers
    text = text.replace('$', '')
    # Replace LaTeX commands with clean text
    text = text.replace('\\times', 'x')
    text = text.replace('\\ge', '≥')
    text = text.replace('\\le', '≤')
    text = text.replace('\\pm', '±')
    text = text.replace('\\operatorname{median}', 'median')
    text = text.replace('\\text{', '').replace('}', '')
    text = text.replace('_{train}', ' latih')
    text = text.replace('_{imputasi}', ' imputasi')
    text = text.replace('\\,', ' ')
    return text.strip()

def build_ops():
    with open('c:/xampp/src/SKRIPSI/chapters/bab4-hasil-dan-pembahasan.md', 'r', encoding='utf-8') as f:
        lines = f.readlines()

    ops = []
    # Set default style
    ops.append({
        "op": "set-default-style",
        "font_family": "Times New Roman",
        "font_size": 12,
        "line_spacing": 150,
        "space_below": 6
    })

    i = 0
    n = len(lines)

    while i < n:
        line = lines[i].rstrip('\r\n')

        # Check for Horizontal Rule
        if line.strip() in ['---', '***', '___']:
            i += 1
            continue

        # Check for Heading 1: e.g. # BAB IV followed by HASIL DAN PEMBAHASAN
        if line.startswith('# BAB IV'):
            if i + 1 < n and (lines[i+1].startswith('HASIL') or lines[i+1].startswith('# HASIL')):
                title = clean_text(lines[i+1].replace('#', ''))
                ops.append({
                    "op": "heading",
                    "text": f"BAB IV\v{title}",
                    "level": "1",
                    "font_family": "Times New Roman",
                    "font_size": 14,
                    "bold": True,
                    "alignment": "CENTER",
                    "space_above": 18,
                    "space_below": 12
                })
                i += 2
                continue
            else:
                ops.append({
                    "op": "heading",
                    "text": "BAB IV\vHASIL DAN PEMBAHASAN",
                    "level": "1",
                    "font_family": "Times New Roman",
                    "font_size": 14,
                    "bold": True,
                    "alignment": "CENTER",
                    "space_above": 18,
                    "space_below": 12
                })
                i += 1
                continue

        # Check for Heading 2: ## 4.x ...
        if line.startswith('## '):
            text = clean_text(line.replace('## ', ''))
            ops.append({
                "op": "heading",
                "text": text,
                "level": "2",
                "font_family": "Times New Roman",
                "font_size": 12,
                "bold": True,
                "alignment": "START",
                "space_above": 12,
                "space_below": 6
            })
            i += 1
            continue

        # Check for Heading 3: ### 4.x.x ...
        if line.startswith('### '):
            text = clean_text(line.replace('### ', ''))
            ops.append({
                "op": "heading",
                "text": text,
                "level": "3",
                "font_family": "Times New Roman",
                "font_size": 12,
                "bold": True,
                "alignment": "START",
                "space_above": 6,
                "space_below": 4
            })
            i += 1
            continue

        # Check for Table
        if line.strip().startswith('|') and line.strip().endswith('|'):
            table_lines = []
            while i < n and lines[i].strip().startswith('|') and lines[i].strip().endswith('|'):
                table_lines.append(lines[i].strip())
                i += 1

            header_raw = [clean_text(c) for c in table_lines[0].strip('|').split('|')]
            header_row = [c for c in header_raw if c] # strip empty if any
            data_rows = []
            for r_line in table_lines[2:]: # skip delimiter
                cells_raw = [clean_text(c) for c in r_line.strip('|').split('|')]
                # pad or match length
                while len(cells_raw) < len(header_row):
                    cells_raw.append('—')
                data_rows.append(cells_raw[:len(header_row)])

            full_table = [header_row] + data_rows
            ops.append({
                "op": "insert-table",
                "table_data": full_table,
                "table_header_bold": True,
                "table_header_bg_color": "#F2F2F2",
                "table_font_family": "Times New Roman",
                "table_font_size": 10,
                "table_border_color": "#B0B0B0",
                "table_border_width": 0.5,
                "space_above": 4,
                "space_below": 8
            })
            continue

        # Check for empty line
        if not line.strip():
            i += 1
            continue

        # List items (bullets or numbers)
        if line.strip().startswith('* ') or line.strip().startswith('- '):
            text = clean_text(line.strip()[2:])
            ops.append({
                "op": "append",
                "text": f"• {text}",
                "font_family": "Times New Roman",
                "font_size": 12,
                "alignment": "JUSTIFIED",
                "indent_first_line": 0,
                "line_spacing": 150,
                "space_below": 3
            })
            i += 1
            continue

        m_num = re.match(r'^(\d+)\.\s+(.*)', line.strip())
        if m_num:
            num = m_num.group(1)
            text = clean_text(m_num.group(2))
            ops.append({
                "op": "append",
                "text": f"{num}. {text}",
                "font_family": "Times New Roman",
                "font_size": 12,
                "alignment": "JUSTIFIED",
                "indent_first_line": 0,
                "line_spacing": 150,
                "space_below": 3
            })
            i += 1
            continue

        # Normal text paragraph or Table Title
        para_lines = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not lines[i].startswith('#') and not lines[i].strip().startswith('|') and not lines[i].strip() in ['---', '***', '___']:
            if lines[i].strip().startswith('* ') or lines[i].strip().startswith('- ') or re.match(r'^\d+\.\s+', lines[i].strip()):
                break
            para_lines.append(lines[i].strip())
            i += 1

        full_para = ' '.join(para_lines)
        if full_para.startswith('**Tabel 4.') and full_para.endswith('**'):
            title_text = clean_text(full_para)
            ops.append({
                "op": "append",
                "text": title_text,
                "font_family": "Times New Roman",
                "font_size": 11,
                "bold": True,
                "alignment": "START",
                "indent_first_line": 0,
                "space_above": 8,
                "space_below": 3
            })
        else:
            para_text = clean_text(full_para)
            ops.append({
                "op": "append",
                "text": para_text,
                "font_family": "Times New Roman",
                "font_size": 12,
                "alignment": "JUSTIFIED",
                "indent_first_line": 28.35,
                "line_spacing": 150,
                "space_below": 6
            })

    return ops

if __name__ == '__main__':
    ops = build_ops()
    print(f"Total clean operations generated: {len(ops)}")
    # Count tables
    tables = [op for op in ops if op.get('op') == 'insert-table']
    print(f"Total tables: {len(tables)}")
    with open('c:/xampp/src/SKRIPSI/bab4_clean_ops.json', 'w', encoding='utf-8') as f:
        json.dump(ops, f, indent=2, ensure_ascii=False)
    print("bab4_clean_ops.json written successfully.")
