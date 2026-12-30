import docx
from docx.shared import Cm, Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')

# Inspect sections and margins
for i, section in enumerate(doc.sections):
    print(f"Section {i}: Top={section.top_margin.cm}cm, Bottom={section.bottom_margin.cm}cm, Left={section.left_margin.cm}cm, Right={section.right_margin.cm}cm")

print("Total paragraphs:", len(doc.paragraphs))
