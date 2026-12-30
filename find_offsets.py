import subprocess
import json

res = subprocess.run(['gdocs.cmd', 'readonly', 'read', '1SwvwepDSOhRRM4l0VhqeqbLOun8SsbyL6TzSrvbbhA8', '--json'], capture_output=True, text=True, encoding='utf-8', shell=True)
data = json.loads(res.stdout)
content = data['tabs'][0]['documentTab']['body']['content']

for elem in content:
    if 'paragraph' in elem:
        text = ''.join(e.get('textRun', {}).get('content', '') for e in elem['paragraph'].get('elements', []))
        for kw in ['BAB III', 'BAB IV', 'BAB V', 'DAFTAR PUSTAKA']:
            if kw in text:
                print(f"{kw} | start={elem['startIndex']} | end={elem['endIndex']} | {repr(text[:60])}")
