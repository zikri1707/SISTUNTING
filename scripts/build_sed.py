# Python script to generate updates.sed
import re

replacements = [
    # Headings
    (r"1.1 Background", "1.1 Latar Belakang"),
    (r"1.2 Research Questions", "1.2 Rumusan Masalah"),
    (r"1.3 Research Scope", "1.3 Batasan Masalah"),
    (r"1.4 Research Objectives", "1.4 Tujuan Penelitian"),
    
    # Combined citations
    (r"\(Sinharoy et al\.\s*2026;\s*Ndagijimana et al\.\s*2023\)", "[21], [15]"),
    (r"\(Bitew, Sparks dan Nyarko 2022;\s*Mulyaningsih et al\.\s*2021\)", "[5], [14]"),
    (r"\(Hendy et al\.\s*2025;\s*Pratiwi, Pramono dan Hardaningsih 2021\)", "[11], [16]"),
    (r"\(Kementerian Kesehatan Republik Indonesia 2020;\s*World Health Organization 2006\)", "[12], [24]"),
    
    # Narrative citations (Author (Year))
    (r"Abdul Goffar, Eliviani dan Ayu Wulandhari\s*\(2025\)", "Abdul Goffar et al. [1]"),
    (r"Ayele et al\.\s*\(2025\)", "Ayele et al. [2]"),
    (r"Banjar et al\.\s*\(2022\)", "Banjar et al. [3]"),
    (r"Bhavnani et al\.\s*\(2021\)", "Bhavnani et al. [4]"),
    (r"Bitew, Sparks dan Nyarko\s*\(2022\)", "Bitew et al. [5]"),
    (r"Breiman\s*\(2001\)", "Breiman [6]"),
    (r"Chawla et al\.\s*\(2002\)", "Chawla et al. [7]"),
    (r"Chen dan Guestrin\s*\(2016\)", "Chen dan Guestrin [8]"),
    (r"Gustriansyah et al\.\s*\(2024\)", "Gustriansyah et al. [9]"),
    (r"Hasdyna et al\.\s*\(2024\)", "Hasdyna et al. [10]"),
    (r"Hendy et al\.\s*\(2025\)", "Hendy et al. [11]"),
    (r"Mgomezulu et al\.\s*\(2025\)", "Mgomezulu et al. [13]"),
    (r"Mulyaningsih et al\.\s*\(2021\)", "Mulyaningsih et al. [14]"),
    (r"Ndagijimana et al\.\s*\(2023\)", "Ndagijimana et al. [15]"),
    (r"Pratiwi, Pramono dan Hardaningsih\s*\(2021\)", "Pratiwi et al. [16]"),
    (r"Puspita dan Kartikasari\s*\(2024\)", "Puspita dan Kartikasari [17]"),
    (r"Religia, Nugroho dan Hadikristanto\s*\(2021\)", "Religia et al. [18]"),
    (r"Shen, Zhao dan Jiang\s*\(2023\)", "Shen et al. [19]"),
    (r"Sinaga, Hayati dan Rahayu\s*\(2026\)", "Sinaga et al. [20]"),
    (r"Sinharoy et al\.\s*\(2026\)", "Sinharoy et al. [21]"),
    (r"Strobl et al\.\s*\(2007\)", "Strobl et al. [22]"),
    (r"Wolpert\s*\(1992\)", "Wolpert [23]"),
    
    # Parenthetical citations ((Author Year))
    (r"\(Abdul Goffar, Eliviani dan Ayu Wulandhari 2025\)", "[1]"),
    (r"\(Ayele et al\.\s*2025\)", "[2]"),
    (r"\(Banjar et al\.\s*2022\)", "[3]"),
    (r"\(Bhavnani et al\.\s*2021\)", "[4]"),
    (r"\(Bitew, Sparks dan Nyarko 2022\)", "[5]"),
    (r"\(Breiman 2001\)", "[6]"),
    (r"\(Chawla et al\.\s*2002\)", "[7]"),
    (r"\(Chen dan Guestrin 2016\)", "[8]"),
    (r"\(Gustriansyah et al\.\s*2024\)", "[9]"),
    (r"\(Hasdyna et al\.\s*2024\)", "[10]"),
    (r"\(Hendy et al\.\s*2025\)", "[11]"),
    (r"\(Kementerian Kesehatan Republik Indonesia 2020\)", "[12]"),
    (r"\(Mgomezulu et al\.\s*2025\)", "[13]"),
    (r"\(Mulyaningsih et al\.\s*2021\)", "[14]"),
    (r"\(Ndagijimana et al\.\s*2023\)", "[15]"),
    (r"\(Pratiwi, Pramono dan Hardaningsih 2021\)", "[16]"),
    (r"\(Puspita dan Kartikasari 2024\)", "[17]"),
    (r"\(Religia, Nugroho dan Hadikristanto 2021\)", "[18]"),
    (r"\(Shen, Zhao dan Jiang 2023\)", "[19]"),
    (r"\(Sinaga, Hayati dan Rahayu 2026\)", "[20]"),
    (r"\(Sinharoy et al\.\s*2026\)", "[21]"),
    (r"\(Strobl et al\.\s*2007\)", "[22]"),
    (r"\(Wolpert 1992\)", "[23]"),
    (r"\(World Health Organization 2006\)", "[24]"),
]

# Write to updates.sed
with open(r'c:\xampp\src\SKRIPSI\updates.sed', 'w', encoding='utf-8') as f:
    for pat, repl in replacements:
        # sed syntax: s#pattern#replacement#
        # For non-regex patterns without special chars, use exact matching; for regex, we can use sed
        # gdocs mutate sed by default matches literally unless --regex is given.
        # So let's provide literal strings where possible!
        literal_pat = pat.replace(r'\.', '.').replace(r'\(', '(').replace(r'\)', ')').replace(r'\s*', ' ')
        f.write(f"s#{literal_pat}#{repl}#\n")

print("Generated c:\\xampp\\src\\SKRIPSI\\updates.sed")
