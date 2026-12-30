import docx

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
for i, p in enumerate(doc.paragraphs):
    blips = p._element.xpath('.//a:blip')
    if blips or 'kerangka' in p.text.lower():
        print(f"P{i}: text='{p.text}' | blips={len(blips)}")
