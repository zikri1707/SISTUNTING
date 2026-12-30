import json

try:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-16') as f:
        data = json.load(f)
except Exception:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

content = data.get('content', [])
for i in range(184, len(content)):
    p = content[i].get('paragraph')
    if p:
        text = "".join(el.get('textRun', {}).get('content', '') for el in p.get('elements', []))
        print(f"Elem {i}: {text[:80].strip()}")
