import subprocess
import json

res = subprocess.run(['gdocs.cmd', 'readonly', 'read', '1SwvwepDSOhRRM4l0VhqeqbLOun8SsbyL6TzSrvbbhA8', '--json', '--comments=false'], capture_output=True, text=True, encoding='utf-8', shell=True)
data = json.loads(res.stdout)
content = data['tabs'][0]['documentTab']['body']['content']

para_idx = 0
for elem in content:
    if 'paragraph' in elem:
        para_idx += 1
        if 210 <= para_idx <= 216:
            text = ''.join(e.get('textRun', {}).get('content', '') for e in elem['paragraph'].get('elements', []))
            style = elem['paragraph'].get('paragraphStyle', {}).get('namedStyleType')
            print(f"P{para_idx} (start={elem['startIndex']}, end={elem['endIndex']}) [{style}]: {repr(text[:80])}")
