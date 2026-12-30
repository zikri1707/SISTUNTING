import docx

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
print("Total Paragraphs:", len(doc.paragraphs))
print("Total Tables:", len(doc.tables))
print("Total Inline Shapes:", len(doc.inline_shapes))

print("\n--- FIRST 20 PARAGRAPHS ---")
for i in range(min(20, len(doc.paragraphs))):
    p = doc.paragraphs[i]
    if p.text.strip():
        print(f"P{i} [{p.alignment}]: {p.text[:80]}")

print("\n--- DAFTAR PUSTAKA PARAGRAPHS ---")
found_bib = False
for i, p in enumerate(doc.paragraphs):
    if "DAFTAR PUSTAKA" in p.text:
        found_bib = True
    if found_bib and i < len(doc.paragraphs):
        print(f"P{i}: {p.text[:75]}")
