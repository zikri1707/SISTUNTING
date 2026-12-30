import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()
sec1 = doc.sections[0]
sec1.different_first_page_header_footer = True
pgNum1 = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="lowerRoman" w:start="1"/>')
sec1._sectPr.append(pgNum1)

# Normal footer for section 1 (pages after cover)
footer1 = sec1.footer
f_p1 = footer1.paragraphs[0]
f_p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
fld1 = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
f_p1._p.append(fld1)

p1 = doc.add_paragraph("Bagian Awal - Halaman Cover (tanpa nomor)")
doc.add_page_break()
p2 = doc.add_paragraph("Bagian Awal - Lembar Pengesahan (halaman ii)")

# Section 2
sec2 = doc.add_section()
sec2.header.is_linked_to_previous = False
sec2.footer.is_linked_to_previous = False
pgNum2 = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="decimal" w:start="1"/>')
sec2._sectPr.append(pgNum2)

footer2 = sec2.footer
f_p2 = footer2.paragraphs[0]
f_p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
fld2 = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
f_p2._p.append(fld2)

p3 = doc.add_paragraph("Bagian Bab 1 (halaman 1)")

doc.save(r'c:\xampp\src\SKRIPSI\test_sec.docx')
print("Successfully generated test_sec.docx with dynamic PAGE fields!")
