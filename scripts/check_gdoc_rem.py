import re

with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\gdoc_check.txt', 'r', encoding='utf-16') as f:
    text = f.read()

bib_pos = text.find('DAFTAR PUSTAKA')
body = text[:bib_pos] if bib_pos != -1 else text

rem = re.findall(r'\([A-Z][a-zA-Z\s,\.\xa0]+\d{4}\)', body)
print("Remaining citations in body:", set(rem))
print("Sample bracket citations found:", re.findall(r'\[\d+\]', body)[:10])
