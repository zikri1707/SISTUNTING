import re
import json

def parse_markdown_to_ops(md_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    ops = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i].rstrip('\r\n')

        # Check for Horizontal Rule
        if line.strip() in ['---', '***', '___']:
            ops.append({'op': 'horizontal-rule'})
            i += 1
            continue

        # Check for Heading 1: e.g. # BAB IV followed by # HASIL DAN PEMBAHASAN
        if line.startswith('# BAB IV'):
            if i + 1 < n and lines[i+1].startswith('# '):
                title = lines[i+1].replace('# ', '').strip()
                ops.append({'op': 'heading', 'text': f'BAB IV\v{title}', 'level': '1'})
                i += 2
                continue
            else:
                ops.append({'op': 'heading', 'text': 'BAB IV\vHASIL DAN PEMBAHASAN', 'level': '1'})
                i += 1
                continue

        # Check for Heading 2: ## 4.x ...
        if line.startswith('## '):
            text = line.replace('## ', '').strip()
            ops.append({'op': 'heading', 'text': text, 'level': '2'})
            i += 1
            continue

        # Check for Heading 3: ### 4.x.x ...
        if line.startswith('### '):
            text = line.replace('### ', '').strip()
            ops.append({'op': 'heading', 'text': text, 'level': '3'})
            i += 1
            continue

        # Check for Table
        if line.strip().startswith('|') and line.strip().endswith('|'):
            # Collect table lines
            table_lines = []
            while i < n and lines[i].strip().startswith('|') and lines[i].strip().endswith('|'):
                table_lines.append(lines[i].strip())
                i += 1
            
            # Parse table lines
            # First row is header, second row is delimiter (| :--- | :--- |)
            header_row = [c.strip().replace('\\<', '<').replace('\\>', '>') for c in table_lines[0].strip('|').split('|')]
            data_rows = []
            for row_line in table_lines[2:]:
                cells = [c.strip().replace('<br>', ' ').replace('\\<', '<').replace('\\>', '>') for c in row_line.strip('|').split('|')]
                data_rows.append(cells)
            
            # Full table data: header + data
            full_table = [header_row] + data_rows
            ops.append({
                'op': 'insert-table',
                'table_data': full_table,
                'table_header_bold': True
            })
            continue

        # Check for empty line
        if not line.strip():
            i += 1
            continue

        # Bullet list item
        if line.strip().startswith('* ') or line.strip().startswith('- '):
            text = line.strip()[2:].strip()
            ops.append({'op': 'append', 'text': f'• {text}'})
            i += 1
            continue

        # Numbered list item
        m_num = re.match(r'^(\d+)\.\s+(.*)', line.strip())
        if m_num:
            num = m_num.group(1)
            text = m_num.group(2)
            ops.append({'op': 'append', 'text': f'{num}. {text}'})
            i += 1
            continue

        # Normal text paragraph
        para_lines = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not lines[i].startswith('#') and not lines[i].strip().startswith('|') and not lines[i].strip() in ['---', '***', '___']:
            if lines[i].strip().startswith('* ') or lines[i].strip().startswith('- ') or re.match(r'^\d+\.\s+', lines[i].strip()):
                break
            para_lines.append(lines[i].strip())
            i += 1
        
        full_para = ' '.join(para_lines)
        # Check if table title (e.g. **Tabel 4.x ...**)
        if full_para.startswith('**Tabel 4.') and full_para.endswith('**'):
            title_text = full_para.replace('**', '')
            ops.append({'op': 'append', 'text': title_text, 'bold': True})
        else:
            ops.append({'op': 'append', 'text': full_para})

    return ops

if __name__ == '__main__':
    md_file = 'c:/xampp/src/SKRIPSI/chapters/bab4-hasil-dan-pembahasan.md'
    ops = parse_markdown_to_ops(md_file)
    print(f'Total ops parsed: {len(ops)}')
    with open('c:/xampp/src/SKRIPSI/bab4_ops.json', 'w', encoding='utf-8') as f:
        json.dump(ops, f, indent=2, ensure_ascii=False)
    print('bab4_ops.json generated successfully.')
