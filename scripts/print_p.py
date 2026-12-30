import docx

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
for i in range(45):
    p = doc.paragraphs[i]
    if p.text.strip():
        print(f"P{i} [{p.style.name}]: {p.text[:70]}")
