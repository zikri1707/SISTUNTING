import json

try:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-16') as f:
        data = json.load(f)
except Exception:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

for elem in data.get('content', []):
    p = elem.get('paragraph')
    if p:
        runs = [el.get('textRun', {}).get('content', '') for el in p.get('elements', [])]
        for r in runs:
            if 'BAB' in r or 'INTRODUCTION' in r:
                print(repr(r))
