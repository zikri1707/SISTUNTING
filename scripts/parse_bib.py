import re

with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\doc_current.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Find bibliography section
bib_pos = text.find('## **DAFTAR PUSTAKA**')
if bib_pos == -1:
    bib_pos = text.find('DAFTAR PUSTAKA')

bib_text = text[bib_pos:]
print("BIB SECTION:")
print(bib_text[:1500])
