import json, re

try:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-16') as f:
        data = json.load(f)
except Exception:
    with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\body.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

full_text = []
for elem in data.get('content', []):
    p = elem.get('paragraph')
    if p:
        for el in p.get('elements', []):
            full_text.append(el.get('textRun', {}).get('content', ''))

doc_str = "".join(full_text)

# Search for "et al"
matches = re.findall(r'[a-zA-Z]+\s+et\s+al[^\w\n\r]{1,5}\(?[0-9]{4}\)?', doc_str)
for m in set(matches):
    print("Match:", repr(m))
