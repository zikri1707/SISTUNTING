import re

with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\doc_current.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Separate body from bibliography
bib_marker = '## **DAFTAR PUSTAKA**'
if bib_marker not in text:
    bib_marker = 'DAFTAR PUSTAKA'

parts = text.split(bib_marker)
body = parts[0]

# List of regex replacements for in-text citations
replacements = [
    # Multiple citations in one paren
    (r'\(Sinharoy et al\.\s*2026;\s*Ndagijimana et al\.\s*2023\)', '[21], [15]'),
    (r'\(Bitew, Sparks dan Nyarko 2022;\s*Mulyaningsih et al\.\s*2021\)', '[5], [14]'),
    (r'\(Hendy et al\.\s*2025;\s*Pratiwi, Pramono dan Hardaningsih 2021\)', '[11], [16]'),
    (r'\(Kementerian Kesehatan Republik Indonesia 2020;\s*World Health Organization 2006\)', '[12], [24]'),
    (r'\(Sinharoy et al\.\s*2026;\s*Ndagijimana et al\.\s*2023;\s*Bitew, Sparks dan Nyarko 2022\)', '[21], [15], [5]'),
    
    # Narrative citations (Author (Year))
    (r'Abdul Goffar, Eliviani dan Ayu Wulandhari\s*\(2025\)', 'Abdul Goffar et al. [1]'),
    (r'Ayele et al\.\s*\(2025\)', 'Ayele et al. [2]'),
    (r'Banjar et al\.\s*\(2022\)', 'Banjar et al. [3]'),
    (r'Bhavnani et al\.\s*\(2021\)', 'Bhavnani et al. [4]'),
    (r'Bitew, Sparks dan Nyarko\s*\(2022\)', 'Bitew et al. [5]'),
    (r'Breiman\s*\(2001\)', 'Breiman [6]'),
    (r'Chawla et al\.\s*\(2002\)', 'Chawla et al. [7]'),
    (r'Chen dan Guestrin\s*\(2016\)', 'Chen dan Guestrin [8]'),
    (r'Gustriansyah et al\.\s*\(2024\)', 'Gustriansyah et al. [9]'),
    (r'Hasdyna et al\.\s*\(2024\)', 'Hasdyna et al. [10]'),
    (r'Hendy et al\.\s*\(2025\)', 'Hendy et al. [11]'),
    (r'Mgomezulu et al\.\s*\(2025\)', 'Mgomezulu et al. [13]'),
    (r'Mulyaningsih et al\.\s*\(2021\)', 'Mulyaningsih et al. [14]'),
    (r'Ndagijimana et al\.\s*\(2023\)', 'Ndagijimana et al. [15]'),
    (r'Pratiwi, Pramono dan Hardaningsih\s*\(2021\)', 'Pratiwi et al. [16]'),
    (r'Puspita dan Kartikasari\s*\(2024\)', 'Puspita dan Kartikasari [17]'),
    (r'Religia, Nugroho dan Hadikristanto\s*\(2021\)', 'Religia et al. [18]'),
    (r'Shen, Zhao dan Jiang\s*\(2023\)', 'Shen et al. [19]'),
    (r'Sinaga, Hayati dan Rahayu\s*\(2026\)', 'Sinaga et al. [20]'),
    (r'Sinharoy et al\.\s*\(2026\)', 'Sinharoy et al. [21]'),
    (r'Strobl et al\.\s*\(2007\)', 'Strobl et al. [22]'),
    (r'Wolpert\s*\(1992\)', 'Wolpert [23]'),
    
    # Parenthetical citations ((Author Year))
    (r'\(Abdul Goffar, Eliviani dan Ayu Wulandhari 2025\)', '[1]'),
    (r'\(Ayele et al\.\s*2025\)', '[2]'),
    (r'\(Banjar et al\.\s*2022\)', '[3]'),
    (r'\(Bhavnani et al\.\s*2021\)', '[4]'),
    (r'\(Bitew, Sparks dan Nyarko 2022\)', '[5]'),
    (r'\(Breiman 2001\)', '[6]'),
    (r'\(Chawla et al\.\s*2002\)', '[7]'),
    (r'\(Chen dan Guestrin 2016\)', '[8]'),
    (r'\(Gustriansyah et al\.\s*2024\)', '[9]'),
    (r'\(Hasdyna et al\.\s*2024\)', '[10]'),
    (r'\(Hendy et al\.\s*2025\)', '[11]'),
    (r'\(Kementerian Kesehatan Republik Indonesia 2020\)', '[12]'),
    (r'\(Mgomezulu et al\.\s*2025\)', '[13]'),
    (r'\(Mulyaningsih et al\.\s*2021\)', '[14]'),
    (r'\(Ndagijimana et al\.\s*2023\)', '[15]'),
    (r'\(Pratiwi, Pramono dan Hardaningsih 2021\)', '[16]'),
    (r'\(Puspita dan Kartikasari 2024\)', '[17]'),
    (r'\(Religia, Nugroho dan Hadikristanto 2021\)', '[18]'),
    (r'\(Shen, Zhao dan Jiang 2023\)', '[19]'),
    (r'\(Sinaga, Hayati dan Rahayu 2026\)', '[20]'),
    (r'\(Sinharoy et al\.\s*2026\)', '[21]'),
    (r'\(Strobl et al\.\s*2007\)', '[22]'),
    (r'\(Wolpert 1992\)', '[23]'),
    (r'\(World Health Organization 2006\)', '[24]'),
]

new_body = body
for pat, repl in replacements:
    new_body, count = re.subn(pat, repl, new_body)
    if count > 0:
        print(f"Replaced {count} instances of {pat[:30]} -> {repl}")

# Check remaining (Author Year) citations
rem = re.findall(r'\([A-Z][a-zA-Z\s,\.]+\d{4}\)', new_body)
print("Remaining potential citations:", set(rem))
