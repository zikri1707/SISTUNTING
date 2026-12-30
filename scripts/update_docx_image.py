import docx
from docx.shared import Inches

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
p = doc.paragraphs[118]
blips = p._element.xpath('.//a:blip')
r_id = blips[0].get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
image_part = doc.part.related_parts[r_id]

print(f"Target relationship ID: {r_id}")
print(f"Original image part content type: {image_part.content_type}, size: {len(image_part.blob)} bytes")

# Replace blob
with open(r'c:\xampp\src\SKRIPSI\gambar\kerangka_kerja_flowchart.png', 'rb') as f:
    new_blob = f.read()

image_part._blob = new_blob
doc.save(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
print("Successfully replaced image in Skripsi_Bab1-3_Revisi_Final.docx!")
