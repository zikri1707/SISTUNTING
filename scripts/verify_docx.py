import docx, re

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
print("--- HEADINGS ---")
for i, p in enumerate(doc.paragraphs):
    if p.style.name.startswith("Heading") or any(p.text.startswith(x) for x in ["1.", "2.", "3.", "DAFTAR"]):
        print(f"P{i}: {p.text}")

print("\n--- SAMPLE BODY WITH CITATIONS ---")
for i in [2, 3, 4, 45, 46, 47]:
    if i < len(doc.paragraphs):
        print(f"P{i}: {doc.paragraphs[i].text[:120]}...")

print("\n--- DAFTAR PUSTAKA SAMPLE ---")
for p in doc.paragraphs[-5:]:
    print(p.text[:100] + "...")
