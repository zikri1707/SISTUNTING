with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\doc_current.md', 'r', encoding='utf-8') as f:
    text = f.read()

bib_pos = text.find('DAFTAR PUSTAKA')
lines = text[bib_pos:].split('\n')
entries = []
curr = []
for line in lines[1:]:
    line = line.strip()
    if not line:
        if curr:
            entries.append(" ".join(curr))
            curr = []
    else:
        curr.append(line)
if curr:
    entries.append(" ".join(curr))

print(f"Total entries: {len(entries)}")
for i, e in enumerate(entries, 1):
    print(f"{i}. {e[:100]}...")
