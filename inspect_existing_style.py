import subprocess
import json

res = subprocess.run(['gdocs.cmd', 'readonly', 'read', '1SwvwepDSOhRRM4l0VhqeqbLOun8SsbyL6TzSrvbbhA8', '--json', '--comments=false'], capture_output=True, text=True, encoding='utf-8', shell=True)
data = json.loads(res.stdout)
content = data['tabs'][0]['documentTab']['body']['content']

# Check paragraph style in Bab 3
for elem in content[:215]:
    if 'paragraph' in elem:
        p = elem['paragraph']
        text = ''.join(e.get('textRun', {}).get('content', '') for e in p.get('elements', []))
        if 'Objek data yang digunakan dalam penelitian ini' in text:
            print("=== Sample Normal Text in Bab 3 ===")
            print("ParagraphStyle:", p.get('paragraphStyle'))
            if p.get('elements'):
                print("TextStyle:", p['elements'][0].get('textRun', {}).get('textStyle'))

# Check table in Bab 3
for elem in content[:215]:
    if 'table' in elem:
        print("\n=== Existing Table in Bab 3 ===")
        t = elem['table']
        print(f"Rows: {t.get('rows')}, Cols: {t.get('columns')}")
        for r_idx, row in enumerate(t.get('tableRows', [])[:3]):
            cells = []
            for cell in row.get('tableCells', []):
                cell_text = ''.join(e.get('textRun', {}).get('content', '') for p in cell.get('content', []) if 'paragraph' in p for e in p['paragraph'].get('elements', []))
                cells.append(cell_text.strip())
            print(f"  Row {r_idx}: {cells}")
        break
