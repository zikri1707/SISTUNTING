import docx
from docx.shared import Cm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os
import re

def build_complete_gunadarma_skripsi():
    doc = docx.Document()
    
    # -------------------------------------------------------------
    # SECTION 1: BAGIAN AWAL (COVER, LEMBAR PENGESAHAN, ABSTRAK, DLL)
    # A4 & MARGIN 4-4-3-3 (Top 4cm, Left 4cm, Bottom 3cm, Right 3cm)
    # Lowercase Roman numerals (i, ii, iii...), Cover has no page number
    # -------------------------------------------------------------
    sec1 = doc.sections[0]
    sec1.page_width = Cm(21.0)
    sec1.page_height = Cm(29.7)
    sec1.top_margin = Cm(4.0)
    sec1.left_margin = Cm(4.0)
    sec1.bottom_margin = Cm(3.0)
    sec1.right_margin = Cm(3.0)
    sec1.different_first_page_header_footer = True
    
    pgNum1 = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="lowerRoman" w:start="1"/>')
    sec1._sectPr.append(pgNum1)
    
    # Footer Section 1
    footer1 = sec1.footer
    f_p1 = footer1.paragraphs[0]
    f_p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld1 = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
    f_p1._p.append(fld1)
    
    def set_font(run, name="Times New Roman", size=12, bold=False, italic=False, color=None):
        run.font.name = name
        run.font.size = Pt(size)
        run.bold = bold
        run.italic = italic
        if color:
            run.font.color.rgb = color

    def add_p(text="", align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6, space_before=0, indent=False):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.space_before = Pt(space_before)
        if indent:
            p.paragraph_format.first_line_indent = Cm(1.0)
        if text:
            r = p.add_run(text)
            set_font(r, size=12)
        return p

    def add_title(text, size=14, space_before=0, space_after=18):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        set_font(r, size=size, bold=True)
        return p

    # =============================================================
    # 1. HALAMAN JUDUL (COVER)
    # =============================================================
    p_univ = doc.add_paragraph()
    p_univ.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_univ.paragraph_format.line_spacing = 1.15
    p_univ.paragraph_format.space_after = Pt(2)
    r1 = p_univ.add_run("UNIVERSITAS GUNADARMA\n")
    set_font(r1, size=14, bold=True)
    r2 = p_univ.add_run("FAKULTAS ILMU KOMPUTER & TEKNOLOGI INFORMASI")
    set_font(r2, size=12, bold=True)

    # Logo Gunadarma (diameter ~6 cm)
    logo_path = r'c:\xampp\src\SKRIPSI\gambar\logo_gunadarma.png'
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(16)
    p_logo.paragraph_format.space_after = Pt(16)
    if os.path.exists(logo_path):
        r_logo = p_logo.add_run()
        r_logo.add_picture(logo_path, width=Cm(6.0))

    # Judul Skripsi
    p_jud = doc.add_paragraph()
    p_jud.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_jud.paragraph_format.line_spacing = 1.15
    p_jud.paragraph_format.space_after = Pt(20)
    r_jud = p_jud.add_run("KLASIFIKASI STATUS GIZI DAN DETEKSI RISIKO STUNTING PADA BALITA MENGGUNAKAN STACKING ENSEMBLE (RANDOM FOREST DAN XGBOOST) DENGAN PENANGANAN SMOTE-NC")
    set_font(r_jud, size=14, bold=True)

    # Identitas Penulis
    p_id = doc.add_paragraph()
    p_id.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_id.paragraph_format.line_spacing = 1.15
    p_id.paragraph_format.space_after = Pt(20)
    r_id = p_id.add_run(
        "Disusun Oleh :\n\n"
        "Nama       : Zikri Zildan\n"
        "NPM        : 10121001\n"
        "Jurusan    : Sistem Informasi\n"
        "Pembimbing : Dr. Kemal Ade Sekarwati, SKom., MMSI."
    )
    set_font(r_id, size=12)

    # Tujuan Karya Ilmiah & Footer
    p_tuj = doc.add_paragraph()
    p_tuj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tuj.paragraph_format.line_spacing = 1.15
    p_tuj.paragraph_format.space_after = Pt(16)
    r_tuj = p_tuj.add_run(
        "Diajukan Guna Melengkapi Sebagian Syarat\n"
        "Dalam Mencapai Gelar Sarjana Strata Satu (S1)\n\n\n"
        "JAKARTA\n"
        "2026"
    )
    set_font(r_tuj, size=12, bold=True)

    doc.add_page_break()

    # =============================================================
    # 2. LEMBAR PERNYATAAN ORIGINALITAS DAN PUBLIKASI
    # =============================================================
    add_title("PERNYATAAN ORIGINALITAS DAN PUBLIKASI", space_before=12, space_after=24)
    
    add_p("Saya yang bertanda tangan di bawah ini,", line_spacing=1.5, space_after=8)
    
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.line_spacing = 1.5
    p_meta.paragraph_format.space_after = Pt(14)
    p_meta.paragraph_format.left_indent = Cm(1.0)
    r_m = p_meta.add_run(
        "Nama           : Zikri Zildan\n"
        "NPM            : 10121001\n"
        "Judul Skripsi  : Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC\n"
        "Tanggal Sidang : 15 November 2026\n"
        "Tanggal Lulus  : 15 November 2026"
    )
    set_font(r_m, size=12)

    add_p(
        "Menyatakan bahwa tulisan ini merupakan hasil karya saya sendiri dan dapat dipublikasikan sepenuhnya oleh Universitas Gunadarma. Segala kutipan dalam bentuk apa pun telah mengikuti kaidah dan etika penulisan ilmiah yang berlaku. Mengenai isi dan tulisan merupakan tanggung jawab penulis, bukan Universitas Gunadarma.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=14, indent=True
    )

    add_p(
        "Demi integritas dan pengembangan ilmu pengetahuan, saya menyetujui untuk memberikan Hak Bebas Royalti Non-Eksklusif (Non-exclusive Royalty-Free Right) kepada Universitas Gunadarma atas karya ilmiah saya ini beserta perangkat yang ada (jika diperlukan). Dengan Hak Bebas Royalti Non-Eksklusif ini, Universitas Gunadarma berhak menyimpan, mengalihmedia/formatkan, mengelola dalam bentuk pangkalan data (database), merawat, dan mempublikasikan skripsi saya selama tetap mencantumkan nama saya sebagai penulis/pencipta dan sebagai pemilik Hak Cipta.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=14, indent=True
    )

    add_p("Demikian pernyataan ini dibuat dengan sebenarnya dan dengan penuh kesadaran.", line_spacing=1.5, space_after=32, indent=True)

    p_ttd_orig = doc.add_paragraph()
    p_ttd_orig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ttd_orig.paragraph_format.line_spacing = 1.15
    p_ttd_orig.paragraph_format.right_indent = Cm(1.5)
    r_to = p_ttd_orig.add_run(
        "Depok, 15 November 2026\n\n\n"
        "[Meterai Rp10.000]\n\n\n"
        "( Zikri Zildan )"
    )
    set_font(r_to, size=12)

    doc.add_page_break()

    # =============================================================
    # 3. LEMBAR PENGESAHAN (KOMISI PEMBIMBING & PANITIA UJIAN + PARAF & STEMPEL)
    # =============================================================
    add_title("LEMBAR PENGESAHAN", space_before=6, space_after=14)

    # Info naskah ringkas
    p_peng_id = doc.add_paragraph()
    p_peng_id.paragraph_format.line_spacing = 1.15
    p_peng_id.paragraph_format.space_after = Pt(10)
    r_pi = p_peng_id.add_run(
        "Judul Skripsi  : Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC\n"
        "Nama           : Zikri Zildan\n"
        "NPM            : 10121001\n"
        "Jurusan        : Sistem Informasi\n"
        "Fakultas       : Ilmu Komputer dan Teknologi Informasi"
    )
    set_font(r_pi, size=11)

    # Subhead Table 1
    p_t1_h = doc.add_paragraph()
    p_t1_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t1_h.paragraph_format.space_before = Pt(8)
    p_t1_h.paragraph_format.space_after = Pt(4)
    r_t1h = p_t1_h.add_run("KOMISI PEMBIMBING")
    set_font(r_t1h, size=11, bold=True)

    # Table 1: Komisi Pembimbing (4 Kolom: NO, NAMA, KEDUDUKAN, PARAF)
    t1 = doc.add_table(rows=4, cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    t1_headers = ["NO", "NAMA", "KEDUDUKAN", "PARAF"]
    t1_data = [
        ["1", "Dr. Kemal Ade Sekarwati, SKom., MMSI.", "Ketua", "paraf"],
        ["2", "Dr. Lintang Yuniar Banowosari, SKom., MSc.", "Anggota", ""],
        ["3", "Dr. Pipit Dewi Arnesia, SKom., MMSI.", "Anggota", ""]
    ]
    for c_i, h in enumerate(t1_headers):
        cell = t1.cell(0, c_i)
        cell.text = h
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.runs[0], size=10, bold=True)
        shd = parse_xml(r'<w:shd {} w:fill="EAEAEA"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shd)

    paraf_path = r'c:\xampp\src\SKRIPSI\gambar\paraf_pembimbing.png'
    for r_i, row in enumerate(t1_data):
        for c_i, val in enumerate(row):
            cell = t1.cell(r_i + 1, c_i)
            cell.text = "" if val == "paraf" else val
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i in [0, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
            if val == "paraf" and os.path.exists(paraf_path):
                r = p.add_run()
                r.add_picture(paraf_path, width=Cm(1.8))
            elif cell.text:
                set_font(p.runs[0], size=9.5)

    # Border Table 1
    for row in t1.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(r'<w:tcBorders {}><w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tcBorders>'.format(nsdecls('w'))))

    p_t1_date = doc.add_paragraph()
    p_t1_date.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_t1_date.paragraph_format.space_before = Pt(2)
    p_t1_date.paragraph_format.space_after = Pt(8)
    r_t1d = p_t1_date.add_run("Tanggal Sidang : 15 November 2026")
    set_font(r_t1d, size=10, italic=True)

    # Subhead Table 2
    p_t2_h = doc.add_paragraph()
    p_t2_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t2_h.paragraph_format.space_before = Pt(4)
    p_t2_h.paragraph_format.space_after = Pt(4)
    r_t2h = p_t2_h.add_run("PANITIA UJIAN")
    set_font(r_t2h, size=11, bold=True)

    # Table 2: Panitia Ujian
    t2 = doc.add_table(rows=6, cols=3)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    t2_headers = ["NO", "NAMA", "KEDUDUKAN"]
    t2_data = [
        ["1", "Prof. Dr. E. S. Margianti, SE., MM.", "Ketua"],
        ["2", "Prof. Dr. Rer. Nat. Achmad Benny Mutiara, SSi., SKom.", "Sekretaris"],
        ["3", "Dr. Kemal Ade Sekarwati, SKom., MMSI.", "Anggota"],
        ["4", "Dr. Lintang Yuniar Banowosari, SKom., MSc.", "Anggota"],
        ["5", "Dr. Pipit Dewi Arnesia, SKom., MMSI.", "Anggota"]
    ]
    for c_i, h in enumerate(t2_headers):
        cell = t2.cell(0, c_i)
        cell.text = h
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.runs[0], size=10, bold=True)
        shd = parse_xml(r'<w:shd {} w:fill="EAEAEA"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shd)

    for r_i, row in enumerate(t2_data):
        for c_i, val in enumerate(row):
            cell = t2.cell(r_i + 1, c_i)
            cell.text = val
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT
            set_font(p.runs[0], size=9.5)

    for row in t2.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(r'<w:tcBorders {}><w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tcBorders>'.format(nsdecls('w'))))

    p_t2_date = doc.add_paragraph()
    p_t2_date.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_t2_date.paragraph_format.space_before = Pt(2)
    p_t2_date.paragraph_format.space_after = Pt(12)
    r_t2d = p_t2_date.add_run("Tanggal Lulus : 15 November 2026")
    set_font(r_t2d, size=10, italic=True)

    # Tanda Tangan Menyetujui & Mengetahui (2 Kolom Tabel Tanpa Border)
    t_ttd = doc.add_table(rows=1, cols=2)
    t_ttd.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_kiri = t_ttd.cell(0, 0)
    c_kanan = t_ttd.cell(0, 1)

    p_kiri = c_kiri.paragraphs[0]
    p_kiri.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_kiri.paragraph_format.line_spacing = 1.15
    r_k = p_kiri.add_run("Menyetujui:\nPembimbing\n\n")
    set_font(r_k, size=11, bold=True)
    if os.path.exists(paraf_path):
        r_p = p_kiri.add_run()
        r_p.add_picture(paraf_path, width=Cm(2.2))
        p_kiri.add_run("\n")
    r_kb = p_kiri.add_run("(Dr. Kemal Ade Sekarwati, SKom., MMSI.)")
    set_font(r_kb, size=11, bold=True)

    stamp_path = r'c:\xampp\src\SKRIPSI\gambar\stempel_gunadarma.png'
    p_kanan = c_kanan.paragraphs[0]
    p_kanan.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_kanan.paragraph_format.line_spacing = 1.15
    r_kn = p_kanan.add_run("Mengetahui:\nKepala Bidang Sidang Ujian\n")
    set_font(r_kn, size=11, bold=True)
    if os.path.exists(stamp_path):
        r_s = p_kanan.add_run()
        r_s.add_picture(stamp_path, width=Cm(3.2))
        p_kanan.add_run("\n")
    r_knb = p_kanan.add_run("(Dr. Edi Sukirman, SSi., MM.)")
    set_font(r_knb, size=11, bold=True)

    # Clear borders of ttd table
    for row in t_ttd.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(r'<w:tcBorders {}><w:top w:val="none"/><w:bottom w:val="none"/><w:left w:val="none"/><w:right w:val="none"/></w:tcBorders>'.format(nsdecls('w'))))

    doc.add_page_break()

    # =============================================================
    # 4. ABSTRAK (BAHASA INDONESIA)
    # =============================================================
    add_title("ABSTRAK", space_before=12, space_after=18)

    p_ab_id = doc.add_paragraph()
    p_ab_id.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_ab_id.paragraph_format.line_spacing = 1.15
    p_ab_id.paragraph_format.space_after = Pt(12)
    r_ab1 = p_ab_id.add_run("Zikri Zildan. 10121001\n")
    set_font(r_ab1, size=12)
    r_ab2 = p_ab_id.add_run("KLASIFIKASI STATUS GIZI DAN DETEKSI RISIKO STUNTING PADA BALITA MENGGUNAKAN STACKING ENSEMBLE (RANDOM FOREST DAN XGBOOST) DENGAN PENANGANAN SMOTE-NC\n")
    set_font(r_ab2, size=12, bold=True)
    r_ab3 = p_ab_id.add_run(
        "Skripsi. Jurusan Sistem Informasi, Fakultas Ilmu Komputer dan Teknologi Informasi, Universitas Gunadarma, 2026.\n"
        "Kata Kunci : Antropometri, Golden Age, Random Forest, SMOTE-NC, Stacking Ensemble, Stunting, XGBoost.\n"
        "(xiv + 85 + Lampiran)"
    )
    set_font(r_ab3, size=12)

    # Single paragraph, single spacing, justify, max 500 words
    abstrak_text = (
        "Status kesehatan dan kecukupan gizi pada anak usia dini merupakan faktor krusial yang menentukan mutu sumber daya manusia di masa depan, "
        "di mana rentang usia 0-59 bulan merupakan periode golden age bagi pertumbuhan otak dan fisik balita. Masalah stunting yang dinilai berdasarkan "
        "indikator Tinggi atau Panjang Badan menurut Umur (TB/U) masih menjadi tantangan kesehatan utama di Indonesia. Meskipun pemantauan antropometri "
        "dilaksanakan secara berkala di Posyandu dan Puskesmas, pengolahan data masih menghadapi hambatan berupa kerumitan penyesuaian tabel baku Z-score "
        "serta ketimpangan distribusi kelas data (class imbalance) di mana kasus stunting berstatus minoritas. Penelitian ini bertujuan membangun model "
        "komputasi cerdas klasifikasi multikelas status gizi dan deteksi risiko stunting balita dengan memadukan algoritma tree-based ensemble learning "
        "melalui arsitektur Stacking Ensemble yang diperkuat teknik Synthetic Minority Over-sampling Technique for Nominal and Continuous (SMOTE-NC). "
        "Dataset yang dianalisis mencakup 1.000 sampel balita usia 0 hingga 59 bulan yang merepresentasikan parameter buku KIA dan sistem pencatatan e-PPGBM "
        "sesuai standar Permenkes RI No. 2 Tahun 2020 dan baku WHO 2006, memuat atribut antropometri terkini serta riwayat kelahiran (berat lahir, panjang lahir, "
        "dan status ASI eksklusif). Data dipartisi secara berstrata (Stratified Split 80:20) di mana SMOTE-NC dienkapsulasi murni di dalam pipeline validasi silang "
        "pada data latih guna mencegah kebocoran informasi (data leakage). Model pembelajar dasar (Base Learners) terdiri atas Random Forest Classifier (bagging) "
        "dan XGBoost Classifier (boosting), sedangkan Logistic Regression bertindak sebagai Meta-Learner tingkat kedua. Penyetelan hyperparameter dilakukan via "
        "GridSearchCV pada validasi silang 5-fold (Stratified 5-Fold Cross-Validation). Hasil eksperimen menunjukkan bahwa integrasi SMOTE-NC di dalam arsitektur "
        "Stacking Ensemble berhasil memitigasi akurasi semu (accuracy paradox), menghasilkan peningkatan Macro Recall dan Macro F1-Score yang signifikan pada "
        "kategori minoritas stunting (stunted dan severely stunted) dibandingkan baseline tanpa SMOTE. Analisis Permutation Feature Importance membuktikan bahwa "
        "tinggi badan terkini, berat lahir, dan usia balita merupakan variabel prediktor dengan daya kontribusi terbesar. Sistem ini terbukti andal sebagai "
        "alat bantu pendukung keputusan bagi kader Posyandu untuk skrining awal stunting balita secara objektif, cepat, dan presisi."
    )
    p_ab_body = doc.add_paragraph()
    p_ab_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ab_body.paragraph_format.line_spacing = 1.0
    p_ab_body.paragraph_format.space_after = Pt(14)
    p_ab_body.paragraph_format.first_line_indent = Cm(1.0)
    r_abb = p_ab_body.add_run(abstrak_text)
    set_font(r_abb, size=12)

    p_ab_foot = doc.add_paragraph()
    p_ab_foot.paragraph_format.space_before = Pt(8)
    r_abf = p_ab_foot.add_run("Daftar Pustaka (2001 - 2026)")
    set_font(r_abf, size=11, italic=True)

    doc.add_page_break()

    # =============================================================
    # 5. ABSTRACT (BAHASA INGGRIS)
    # =============================================================
    add_title("ABSTRACT", space_before=12, space_after=18)

    p_eng_id = doc.add_paragraph()
    p_eng_id.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_eng_id.paragraph_format.line_spacing = 1.15
    p_eng_id.paragraph_format.space_after = Pt(12)
    r_en1 = p_eng_id.add_run("Zikri Zildan. 10121001\n")
    set_font(r_en1, size=12)
    r_en2 = p_eng_id.add_run("NUTRITIONAL STATUS CLASSIFICATION AND EARLY STUNTING RISK DETECTION IN UNDER-FIVE CHILDREN USING STACKING ENSEMBLE (RANDOM FOREST AND XGBOOST) WITH SMOTE-NC HANDLING\n")
    set_font(r_en2, size=12, bold=True)
    r_en3 = p_eng_id.add_run(
        "Undergraduate Thesis. Department of Information Systems, Faculty of Computer Science and Information Technology, Universitas Gunadarma, 2026.\n"
        "Keywords : Child Anthropometry, Golden Age, Random Forest, SMOTE-NC, Stacking Ensemble, Stunting, XGBoost.\n"
        "(xiv + 85 + Appendices)"
    )
    set_font(r_en3, size=12)

    abstract_en_text = (
        "Early childhood nutritional status and healthcare adequacy are critical determinants of future human resource quality, with the under-five period "
        "(0-59 months) representing the golden age for cognitive and physical growth. Malnutrition, specifically stunting assessed via Height/Length-for-Age (H/A) "
        "indicators, remains a prominent public health challenge in Indonesia. Although regular anthropometric monitoring is conducted across Posyandu and Puskesmas "
        "facilities, data processing faces bottlenecks including Z-score lookup complexity and acute class distribution imbalance where stunted instances form "
        "a distinct minority. This research develops an intelligent computational multi-class classification model for nutritional status and early stunting risk detection "
        "by combining tree-based ensemble learning algorithms within a Stacking Ensemble architecture bolstered by the Synthetic Minority Over-sampling Technique "
        "for Nominal and Continuous (SMOTE-NC). The dataset encompasses 1,000 under-five children records (aged 0-59 months) replicating biological growth "
        "parameters from maternal-child health (KIA) handbooks and e-PPGBM registries under Ministry of Health Regulation No. 2/2020 and WHO 2006 standards, "
        "incorporating current anthropometry and perinatal birth history (birth weight, birth length, and exclusive breastfeeding status). A Stratified 80:20 "
        "Train-Test Split was enforced, with SMOTE-NC encapsulated strictly inside the training cross-validation pipeline to eliminate data leakage. "
        "The primary base learners comprise Random Forest Classifier (bagging) and XGBoost Classifier (boosting), aggregated by a second-level Logistic Regression "
        "meta-learner. Hyperparameter tuning was conducted via GridSearchCV over Stratified 5-Fold Cross-Validation. Empirical results demonstrate that integrating "
        "SMOTE-NC within the Stacking Ensemble framework successfully resolves the accuracy paradox, achieving substantial enhancements in Macro Recall and "
        "Macro F1-Score across minority stunting categories (stunted and severely stunted) compared to unhandled baselines. Permutation Feature Importance confirms "
        "that current height, birth weight, and chronological age provide the highest predictive contribution. The system proves robust as an objective, "
        "rapid decision-support instrument for community healthcare workers in precision stunting screening."
    )
    p_en_body = doc.add_paragraph()
    p_en_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_en_body.paragraph_format.line_spacing = 1.0
    p_en_body.paragraph_format.space_after = Pt(14)
    p_en_body.paragraph_format.first_line_indent = Cm(1.0)
    r_enb = p_en_body.add_run(abstract_en_text)
    set_font(r_enb, size=12)

    p_en_foot = doc.add_paragraph()
    p_en_foot.paragraph_format.space_before = Pt(8)
    r_enf = p_en_foot.add_run("Bibliography (2001 - 2026)")
    set_font(r_enf, size=11, italic=True)

    doc.add_page_break()

    # =============================================================
    # 6. KATA PENGANTAR (URUTAN PENERIMA UCAPAN SESUAI PEDOMAN GUNADARMA)
    # =============================================================
    add_title("KATA PENGANTAR", space_before=12, space_after=24)

    add_p(
        "Puji dan syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa atas limpahan rahmat, taufik, dan hidayah-Nya, sehingga penulis dapat menyelesaikan penulisan skripsi ini dengan judul \"Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC\" tepat pada waktunya.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=10, indent=True
    )
    add_p(
        "Penulisan skripsi ini disusun guna melengkapi salah satu syarat kelulusan dalam mencapai gelar Sarjana Komputer (S.Kom.) pada Jurusan Sistem Informasi, Fakultas Ilmu Komputer dan Teknologi Informasi, Universitas Gunadarma.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=10, indent=True
    )
    add_p(
        "Dalam proses penyusunan skripsi ini, penulis menyadari sepenuhnya bahwa kelancaran dan keberhasilan penelitian ini tidak terlepas dari bimbingan, dorongan, masukan, dan bantuan tulus dari berbagai pihak. Oleh karena itu, dengan kerendahan hati penulis menyampaikan ucapan terima kasih dan penghargaan setinggi-tingginya kepada:",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=10, indent=True
    )

    ucapan_list = [
        ("1. ", "Prof. Dr. E. S. Margianti, SE., MM.", ", selaku Rektor Universitas Gunadarma."),
        ("2. ", "Prof. Dr. Rer. Nat. Achmad Benny Mutiara, SSi., SKom.", ", selaku Dekan Fakultas Ilmu Komputer dan Teknologi Informasi Universitas Gunadarma."),
        ("3. ", "Dr. Setia Wirawan, SKom., MMSI.", ", selaku Ketua Jurusan Sistem Informasi Universitas Gunadarma."),
        ("4. ", "Dr. Edi Sukirman, SSi., MM.", ", selaku Kepala Bagian Sidang Ujian Skripsi Universitas Gunadarma."),
        ("5. ", "Dr. Kemal Ade Sekarwati, SKom., MMSI.", ", selaku Dosen Pembimbing Skripsi yang telah melimpahkan bimbingan keilmuan, ketelitian, kesabaran, serta arahan metodologis yang sangat berharga selama penyusunan naskah ini."),
        ("6. ", "Bapak dan Ibu Dosen serta Staf Sekretariat Jurusan Sistem Informasi Universitas Gunadarma", " yang telah memberikan bekal ilmu pengetahuan yang berharga selama masa perkuliahan."),
        ("7. ", "Rekan-rekan mahasiswa seperjuangan Jurusan Sistem Informasi angkatan 2022", ", atas kerja sama, semangat, diskusi ilmiah, serta kebersamaan selama masa studi."),
        ("8. ", "Orang tua, ayahanda dan ibunda tercinta, serta segenap keluarga besar", ", yang tiada henti memanjatkan doa tulus, memberikan cinta kasih, pengorbanan, dan dukungan moril maupun materiil yang tak terhingga.")
    ]

    for num, bold_name, text_desc in ucapan_list:
        p_u = doc.add_paragraph()
        p_u.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_u.paragraph_format.line_spacing = 1.5
        p_u.paragraph_format.space_after = Pt(4)
        p_u.paragraph_format.left_indent = Cm(0.8)
        r_n = p_u.add_run(num)
        set_font(r_n, size=12)
        r_b = p_u.add_run(bold_name)
        set_font(r_b, size=12, bold=True)
        r_d = p_u.add_run(text_desc)
        set_font(r_d, size=12)

    add_p(
        "Penulis menyadari bahwa tulisan ini masih memiliki keterbatasan. Oleh sebab itu, kritik dan saran yang konstruktif dari pembaca sangat diharapkan demi penyempurnaan karya ilmiah ini. Akhir kata, semoga skripsi ini dapat memberikan manfaat nyata bagi pengembangan ilmu pengetahuan dan aplikasi kesehatan masyarakat.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_before=8, space_after=24, indent=True
    )

    p_ttd_kp = doc.add_paragraph()
    p_ttd_kp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ttd_kp.paragraph_format.line_spacing = 1.15
    p_ttd_kp.paragraph_format.right_indent = Cm(1.5)
    r_tkp = p_ttd_kp.add_run(
        "Depok, 15 November 2026\n\n\n\n"
        "Penulis,\n\n"
        "( Zikri Zildan )"
    )
    set_font(r_tkp, size=12)

    doc.add_page_break()

    # =============================================================
    # 7. DAFTAR ISI
    # =============================================================
    add_title("DAFTAR ISI", space_before=12, space_after=24)

    daftar_isi_entries = [
        ("HALAMAN JUDUL", "i", True),
        ("LEMBAR PERNYATAAN ORIGINALITAS DAN PUBLIKASI", "ii", True),
        ("LEMBAR PENGESAHAN", "iii", True),
        ("ABSTRAK", "iv", True),
        ("ABSTRACT", "v", True),
        ("KATA PENGANTAR", "vi", True),
        ("DAFTAR ISI", "viii", True),
        ("DAFTAR TABEL", "x", True),
        ("DAFTAR GAMBAR", "xi", True),
        ("DAFTAR LAMPIRAN", "xii", True),
        ("", "", False),
        ("1. PENDAHULUAN", "1", True),
        ("   1.1 Latar Belakang", "1", False),
        ("   1.2 Rumusan Masalah", "4", False),
        ("   1.3 Batasan Masalah", "5", False),
        ("   1.4 Tujuan Penelitian", "6", False),
        ("   1.5 Metode Penelitian", "7", False),
        ("   1.6 Sistematika Penulisan", "8", False),
        ("", "", False),
        ("2. TINJAUAN PUSTAKA", "10", True),
        ("   2.1 Konsep Gizi Balita dan Periode Golden Age", "10", False),
        ("   2.2 Standar Antropometri Anak dan Klasifikasi Status Gizi", "12", False),
        ("   2.3 Penanganan Ketidakseimbangan Kelas Data dengan SMOTE-NC", "16", False),
        ("   2.4 Konsep Ensemble Learning", "19", False),
        ("       2.4.1 Random Forest (Bagging)", "20", False),
        ("       2.4.2 Extreme Gradient Boosting / XGBoost (Boosting)", "22", False),
        ("       2.4.3 Arsitektur Stacking Ensemble Learning", "25", False),
        ("   2.5 Validasi Silang, Evaluasi Metrik, dan Permutation Feature Importance", "28", False),
        ("   2.6 Telaah Penelitian Terdahulu", "32", False),
        ("", "", False),
        ("3. METODE PENELITIAN", "36", True),
        ("   3.1 Kerangka Kerja Penelitian", "36", False),
        ("   3.2 Sumber, Karakteristik, dan Keterbatasan Asal Data", "39", False),
        ("   3.3 Pembagian Partisi Data (Stratified Data Splitting)", "43", False),
        ("   3.4 Prapemrosesan Data dan Penempatan SMOTE-NC di dalam Pipeline", "45", False),
        ("   3.5 Perancangan Arsitektur Model dan Ruang Pencarian Hyperparameter", "49", False),
        ("   3.6 Skenario Pengujian, Evaluasi Metrik, dan Permutation Feature Importance", "53", False),
        ("   3.7 Keterbatasan Metodologis Penelitian", "57", False),
        ("", "", False),
        ("DAFTAR PUSTAKA", "59", True),
        ("LAMPIRAN", "L-1", True)
    ]

    for title, page_no, is_bold in daftar_isi_entries:
        if not title:
            p_sp = doc.add_paragraph()
            p_sp.paragraph_format.space_after = Pt(2)
            continue
        p_di = doc.add_paragraph()
        p_di.paragraph_format.line_spacing = 1.0
        p_di.paragraph_format.space_after = Pt(3)
        
        dots_len = max(5, 75 - len(title))
        dots = " " + ("." * dots_len) + " "
        line_str = f"{title}{dots}{page_no}"
        
        r = p_di.add_run(line_str)
        set_font(r, size=11, bold=is_bold)

    doc.add_page_break()

    # =============================================================
    # 8. DAFTAR TABEL
    # =============================================================
    add_title("DAFTAR TABEL", space_before=12, space_after=24)

    daftar_tabel_entries = [
        ("Tabel 3.1. Variabel Prediktor Masukan dan Target Klasifikasi", "41"),
        ("Tabel 3.2. Distribusi Frekuensi Sampel Kelas Target Sebelum Partisi", "42"),
        ("Tabel 3.3. Ruang Pencarian Hyperparameter GridSearchCV (Base & Meta Learners)", "51")
    ]
    for tit, pg in daftar_tabel_entries:
        p_dt = doc.add_paragraph()
        p_dt.paragraph_format.line_spacing = 1.15
        p_dt.paragraph_format.space_after = Pt(4)
        dots_len = max(5, 75 - len(tit))
        dots = " " + ("." * dots_len) + " "
        r = p_dt.add_run(f"{tit}{dots}{pg}")
        set_font(r, size=11)

    doc.add_page_break()

    # =============================================================
    # 9. DAFTAR GAMBAR
    # =============================================================
    add_title("DAFTAR GAMBAR", space_before=12, space_after=24)

    daftar_gambar_entries = [
        ("Gambar 3.1. Diagram Alir Kerangka Kerja Penelitian Skripsi", "38")
    ]
    for tit, pg in daftar_gambar_entries:
        p_dg = doc.add_paragraph()
        p_dg.paragraph_format.line_spacing = 1.15
        p_dg.paragraph_format.space_after = Pt(4)
        dots_len = max(5, 75 - len(tit))
        dots = " " + ("." * dots_len) + " "
        r = p_dg.add_run(f"{tit}{dots}{pg}")
        set_font(r, size=11)

    doc.add_page_break()

    # =============================================================
    # 10. DAFTAR LAMPIRAN
    # =============================================================
    add_title("DAFTAR LAMPIRAN", space_before=12, space_after=24)

    daftar_lampiran_entries = [
        ("Lampiran 1. Source Code Pipeline Machine Learning & Stacking Ensemble (train_model.py)", "L-1"),
        ("Lampiran 2. Sampel Dataset 1.000 Balita (Parameter Antropometri & Riwayat Kelahiran)", "L-6"),
        ("Lampiran 3. Hasil Pengujian Hyperparameter dan Confusion Matrix Model", "L-10")
    ]
    for tit, pg in daftar_lampiran_entries:
        p_dl = doc.add_paragraph()
        p_dl.paragraph_format.line_spacing = 1.15
        p_dl.paragraph_format.space_after = Pt(4)
        dots_len = max(5, 75 - len(tit))
        dots = " " + ("." * dots_len) + " "
        r = p_dl.add_run(f"{tit}{dots}{pg}")
        set_font(r, size=11)

    # =============================================================
    # 11. SECTION 2: BAGIAN ISI (BAB 1, BAB 2, BAB 3, DAFTAR PUSTAKA)
    # Arabic numerals (1, 2, 3...) starting at 1, centered in footer
    # =============================================================
    sec2 = doc.add_section()
    sec2.page_width = Cm(21.0)
    sec2.page_height = Cm(29.7)
    sec2.top_margin = Cm(4.0)
    sec2.left_margin = Cm(4.0)
    sec2.bottom_margin = Cm(3.0)
    sec2.right_margin = Cm(3.0)
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False

    pgNum2 = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="decimal" w:start="1"/>')
    sec2._sectPr.append(pgNum2)

    footer2 = sec2.footer
    f_p2 = footer2.paragraphs[0]
    f_p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld2 = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
    f_p2._p.append(fld2)

    # Read gunadarma_doc.md
    with open(r'c:\xampp\src\SKRIPSI\gunadarma_doc.md', 'r', encoding='utf-8') as f:
        content = f.read()

    def format_run(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color=None):
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
        if color:
            run.font.color.rgb = color

    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, size_pt=14, bold=True)
        return p

    def add_subheading_1(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, size_pt=12, bold=True)
        return p

    def add_subheading_2(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, size_pt=12, bold=True)
        return p

    def add_body_p(text, indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        if indent:
            p.paragraph_format.first_line_indent = Cm(1.0)
        
        tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith('**') and tok.endswith('**'):
                r = p.add_run(tok[2:-2])
                format_run(r, bold=True)
            elif tok.startswith('*') and tok.endswith('*'):
                r = p.add_run(tok[1:-1])
                format_run(r, italic=True)
            else:
                r = p.add_run(tok)
                format_run(r)
        return p

    # Split into lines
    lines = content.split('\n')
    i = 0
    table_rows = []

    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            i += 1
            continue

        # Check Table
        if line.startswith('|') and '|' in line[1:]:
            table_rows.append(line)
            i += 1
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_rows.append(lines[i].strip())
                i += 1
            
            if len(table_rows) >= 3:
                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap.paragraph_format.space_before = Pt(12)
                p_cap.paragraph_format.space_after = Pt(6)
                p_cap.paragraph_format.keep_with_next = True
                r = p_cap.add_run("Tabel 3.1. Variabel Prediktor Masukan dan Target Klasifikasi")
                format_run(r, size_pt=11, bold=True)

                header_cells = [c.strip() for c in table_rows[0].split('|')[1:-1]]
                data_rows = []
                for r_idx in range(2, len(table_rows)):
                    data_rows.append([c.strip() for c in table_rows[r_idx].split('|')[1:-1]])
                
                table = doc.add_table(rows=len(data_rows) + 1, cols=len(header_cells))
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                
                # Header row
                for col_idx, h_text in enumerate(header_cells):
                    cell = table.cell(0, col_idx)
                    cell.text = h_text.replace('**', '')
                    for p in cell.paragraphs:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p.paragraph_format.space_after = Pt(2)
                        p.paragraph_format.space_before = Pt(2)
                        for r in p.runs:
                            format_run(r, size_pt=10, bold=True)
                    shd = parse_xml(r'<w:shd {} w:fill="F2F2F2"/>'.format(nsdecls('w')))
                    cell._tc.get_or_add_tcPr().append(shd)

                # Data rows
                for row_idx, r_data in enumerate(data_rows):
                    for col_idx, d_text in enumerate(r_data):
                        if col_idx < len(header_cells):
                            cell = table.cell(row_idx + 1, col_idx)
                            cell.text = d_text.replace('**', '').replace('*', '')
                            for p in cell.paragraphs:
                                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
                                p.paragraph_format.space_after = Pt(2)
                                p.paragraph_format.space_before = Pt(2)
                                p.paragraph_format.line_spacing = 1.15
                                for r in p.runs:
                                    format_run(r, size_pt=9.5)
                
                # Borders
                for row in table.rows:
                    for cell in row.cells:
                        tcPr = cell._tc.get_or_add_tcPr()
                        borders = parse_xml(
                            r'<w:tcBorders {}><w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
                            r'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
                            r'<w:left w:val="none"/><w:right w:val="none"/></w:tcBorders>'.format(nsdecls('w'))
                        )
                        tcPr.append(borders)
                
                p_after = doc.add_paragraph()
                p_after.paragraph_format.space_before = Pt(6)
                p_after.paragraph_format.space_after = Pt(6)

            table_rows = []
            continue

        # Check Chapter Headings (1. PENDAHULUAN, 2. TINJAUAN PUSTAKA, 3. METODE PENELITIAN, DAFTAR PUSTAKA)
        if line in ["1. PENDAHULUAN", "2. TINJAUAN PUSTAKA", "3. METODE PENELITIAN", "DAFTAR PUSTAKA", "## DAFTAR PUSTAKA"]:
            title_text = line.replace("## ", "")
            if title_text != "1. PENDAHULUAN":
                doc.add_page_break()
            add_chapter_title(title_text)
            i += 1
            continue

        # Check Subheadings Level 1 (e.g. ### 1.1 Latar Belakang or 1.1 Latar Belakang)
        sub1_match = re.match(r'^(?:###\s*)?([1-3]\.[0-9]+)\s+(.+)$', line)
        if sub1_match:
            num = sub1_match.group(1)
            title = sub1_match.group(2).replace('**', '')
            add_subheading_1(f"{num} {title}")
            i += 1
            continue

        # Check Subheadings Level 2 (e.g. #### 2.4.1 ... or 2.4.1 ...)
        sub2_match = re.match(r'^(?:####\s*)?([1-3]\.[0-9]+\.[0-9]+)\s+(.+)$', line)
        if sub2_match:
            num = sub2_match.group(1)
            title = sub2_match.group(2).replace('**', '')
            add_subheading_2(f"{num} {title}")
            i += 1
            continue

        # Check Gambar insertion trigger
        if "Keterkaitan antar-tahap penelitian disajikan secara sistematis dalam diagram alir berikut" in line:
            add_body_p(line)
            # Insert image
            img_path = r'c:\xampp\src\SKRIPSI\gambar\kerangka_kerja_flowchart.png'
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(12)
                p_img.paragraph_format.space_after = Pt(6)
                run_img = p_img.add_run()
                run_img.add_picture(img_path, width=Inches(4.5))

                p_cap = doc.add_paragraph()
                p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cap.paragraph_format.space_before = Pt(4)
                p_cap.paragraph_format.space_after = Pt(14)
                p_cap.paragraph_format.keep_with_next = True
                r_cap = p_cap.add_run("Gambar 3.1. Diagram Alir Kerangka Kerja Penelitian")
                format_run(r_cap, size_pt=11, bold=True)
            i += 1
            continue

        # Check Bibliography entries
        bib_match = re.match(r'^\[(\d+)\]\s+(.+)$', line)
        if bib_match:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.first_line_indent = Cm(-0.8)
            r = p.add_run(line)
            format_run(r, size_pt=12)
            i += 1
            continue

        # List items (1. ..., - ...)
        list_match = re.match(r'^(?:[0-9]+\.|\-|\*)\s+(.+)$', line)
        if list_match:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Cm(0.8)
            
            bullet_text = line
            tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*)', bullet_text)
            for tok in tokens:
                if not tok:
                    continue
                if tok.startswith('**') and tok.endswith('**'):
                    r = p.add_run(tok[2:-2])
                    format_run(r, bold=True)
                elif tok.startswith('*') and tok.endswith('*'):
                    r = p.add_run(tok[1:-1])
                    format_run(r, italic=True)
                else:
                    r = p.add_run(tok)
                    format_run(r)
            i += 1
            continue

        # Normal body paragraph
        add_body_p(line)
        i += 1

    out_file = r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx'
    doc.save(out_file)
    print("Successfully built FULL Skripsi document with preliminary pages into:", out_file)

if __name__ == "__main__":
    build_complete_gunadarma_skripsi()
