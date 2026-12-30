with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\gdoc_check.txt', 'r', encoding='utf-16') as f:
    text = f.read()

bib_pos = text.find('## DAFTAR PUSTAKA')
if bib_pos == -1:
    bib_pos = text.find('DAFTAR PUSTAKA')

print(text[bib_pos:bib_pos+2000])
