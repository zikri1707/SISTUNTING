import docx, re

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
citations = []
for p in doc.paragraphs:
    found = re.findall(r'\([A-Z][a-zA-Z\s,\.]+\d{4}\)', p.text)
    if found:
        citations.extend(found)

print(f"Total citations found: {len(citations)}")
print("Sample:", set(citations[:10]))
