import json

try:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-16') as f:
        data = json.load(f)
except Exception:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

for i, elem in enumerate(data.get('content', [])):
    p = elem.get('paragraph')
    if p:
        style = p.get('paragraphStyle', {}).get('namedStyleType', '')
        full_text = "".join(el.get('textRun', {}).get('content', '') for el in p.get('elements', []))
        if 'HEADING' in style or 'BAB' in full_text or 'DAFTAR PUSTAKA' in full_text:
            print(f"Elem {i} [{style}]: {repr(full_text.strip())}")
