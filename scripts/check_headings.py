import docx

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
for i, p in enumerate(doc.paragraphs):
    if p.style.name.startswith('Heading') or p.text.startswith('BAB') or p.text.startswith('1.') or p.text.startswith('2.') or p.text.startswith('3.'):
        print(f"P{i} [{p.style.name}]: {p.text}")
