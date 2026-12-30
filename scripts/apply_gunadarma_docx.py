import docx
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

doc = docx.Document(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')

# 1. Margins: 4-4-3-3 (Top 4cm, Left 4cm, Bottom 3cm, Right 3cm)
for s in doc.sections:
    s.top_margin = Cm(4)
    s.left_margin = Cm(4)
    s.bottom_margin = Cm(3)
    s.right_margin = Cm(3)

# 2. Bibliography entries according to Gunadarma format
gunadarma_bib = [
    "[1] E. Abdul Goffar, R. Eliviani, dan L. Ayu Wulandhari, \u201cStunting prediction modeling in toddlers using a machine learning approach and model implementation for mobile application,\u201d Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi), vol. 9, no. 3, hal. 670\u2013676, 2025. https://doi.org/10.29207/resti.v9i3.6450.",
    "[2] Ayele, M. K., G. A. Baye, S. H. Yesuf, A. A. Engda, and E. T. Mitiku, \u201cPredicting stunting status among under five children in Ethiopia using ensemble machine learning algorithms,\u201d Scientific Reports, vol. 15, no. 1, art. 27907, 2025. https://doi.org/10.1038/s41598-025-03206-1.",
    "[3] M. F. Banjar, Irawati, F. Umar, dan L. N. Hayati, \u201cAnalysis of stroke classification using random forest method,\u201d ILKOM Jurnal Ilmiah, vol. 14, no. 3, hal. 186\u2013193, 2022. https://doi.org/10.33096/ilkom.v14i3.1252.186-193.",
    "[4] Bhavnani, S., D. Mukherjee, S. Bhopal, K. K. Sharma, J. Dasgupta, G. Divan, S. Soremekun, R. Roy, B. Kirkwood, and V. Patel, \u201cThe association of a novel digital tool for assessment of early childhood cognitive development, \u2018DEvelopmental assessment on an E-Platform (DEEP),\u2019 with growth in rural India: A proof of concept study,\u201d eClinicalMedicine, vol. 37, art. 100964, 2021. https://doi.org/10.1016/j.eclinm.2021.100964.",
    "[5] Bitew, F. H., C. S. Sparks, and S. H. Nyarko, \u201cMachine learning algorithms for predicting undernutrition among under-five children in Ethiopia,\u201d Public Health Nutrition, vol. 25, no. 4, hal. 844\u2013855, 2022. https://doi.org/10.1017/S1368980021004262.",
    "[6] Breiman, L., \u201cRandom forests,\u201d Machine Learning, vol. 45, no. 1, hal. 5\u201332, 2001. https://doi.org/10.1023/A:1010933404324.",
    "[7] Chawla, N. V., K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer, \u201cSMOTE: Synthetic minority over-sampling technique,\u201d Journal of Artificial Intelligence Research, vol. 16, hal. 321\u2013357, 2002. https://doi.org/10.1613/jair.953.",
    "[8] Chen, T., and C. Guestrin, \u201cXGBoost: A scalable tree boosting system,\u201d in Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, New York: ACM, hal. 785\u2013794, 2016. https://doi.org/10.1145/2939672.2939785.",
    "[9] R. Gustriansyah, N. Suhandi, S. Puspasari, dan A. Sanmorino, \u201cMachine learning method to predict the toddlers\u2019 nutritional status,\u201d Jurnal INFOTEL, vol. 16, no. 1, hal. 32\u201343, 2024. https://doi.org/10.20895/infotel.v15i4.988.",
    "[10] N. Hasdyna, R. K. Dinata, Rahmi, dan T. I. Fajri, \u201cHybrid machine learning for stunting prevalence: A novel comprehensive approach to its classification, prediction, and clustering optimization in Aceh, Indonesia,\u201d Informatics, vol. 11, no. 4, art. 89, 2024. https://doi.org/10.3390/informatics11040089.",
    "[11] Hendy, A., R. K. Ibrahim, S. M. F. Abdelaliem, A. Zaher, S. A. Alkubati, R. G. A. El-kader, and A. Hendy, \u201cSupervised machine learning for classification and prediction of stunting among under-five Egyptian children,\u201d BMC Pediatrics, vol. 25, no. 1, art. 681, 2025. https://doi.org/10.1186/s12887-025-06138-x.",
    "[12] Kementerian Kesehatan Republik Indonesia, Peraturan Menteri Kesehatan Republik Indonesia Nomor 2 Tahun 2020 tentang Standar Antropometri Anak, Jakarta: Kemenkes RI, 2020.",
    "[13] Mgomezulu, W. R., P. Thangata, B. L. Mkandawire, and N. Amoah, \u201cAdvancing predictive analytics in child malnutrition: Machine, ensemble and deep learning models with balanced class distribution for early detection of stunting and wasting,\u201d Human Nutrition & Metabolism, vol. 38, art. 200340, 2025. https://doi.org/10.1016/j.hnm.2025.200340.",
    "[14] T. Mulyaningsih, I. Mohanty, V. Widyaningsih, T. A. Gebremedhin, R. Miranti, dan W. H. Wiyono, \u201cBeyond personal factors: Multilevel determinants of childhood stunting in Indonesia,\u201d PLOS ONE, vol. 16, no. 11, art. e0260265, 2021. https://doi.org/10.1371/journal.pone.0260265.",
    "[15] Ndagijimana, S., I. H. Kabano, E. Masabo, and J. M. Ntaganda, \u201cPrediction of stunting among under-5 children in Rwanda using machine learning techniques,\u201d Journal of Preventive Medicine and Public Health, vol. 56, no. 1, hal. 41\u201349, 2023. https://doi.org/10.3961/jpmph.22.388.",
    "[16] R. Pratiwi, A. Pramono, dan G. Hardaningsih, \u201cRisk factor of growth faltering in infants aged 2-12 months,\u201d Jurnal Gizi Indonesia (The Indonesian Journal of Nutrition), vol. 10, no. 1, hal. 72\u201379, 2021. https://doi.org/10.14710/jgi.10.1.72-79.",
    "[17] E. R. Puspita dan M. D. Kartikasari, \u201cIdentifying the cluster of families at risk of stunting in Yogyakarta using hierarchical and non-hierarchical approach,\u201d Jurnal Ilmiah Kursor, vol. 12, no. 4, hal. 185\u2013194, 2024. https://doi.org/10.21107/kursor.v12i4.358.",
    "[18] Y. Religia, A. Nugroho, dan W. Hadikristanto, \u201cAnalisis perbandingan algoritma optimasi pada random forest untuk klasifikasi data bank marketing,\u201d Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi), vol. 5, no. 1, hal. 187\u2013192, 2021. https://doi.org/10.29207/resti.v5i1.2813.",
    "[19] Shen, H., H. Zhao, and Y. Jiang, \u201cMachine learning algorithms for predicting stunting among under-five children in Papua New Guinea,\u201d Children, vol. 10, no. 10, art. 1638, 2023. https://doi.org/10.3390/children10101638.",
    "[20] M. D. Sinaga, R. S. Hayati, dan N. Rahayu, \u201cComparative evaluation of ensemble machine learning models for child stunting prediction using routine anthropometric data in Indonesia,\u201d JUITA: Jurnal Informatika, vol. 14, no. 2, hal. 1\u201310, 2026. https://doi.org/10.30595/juita.v14i2.29709.",
    "[21] Sinharoy, S., H. Reese, T. Clasen, and S. S. Sinharoy, \u201cApplying machine learning to predict stunting in children under 5 years old based on water, sanitation and hygiene behaviors and infrastructure,\u201d PLOS ONE, vol. 21, no. 3, art. e0343796, 2026. https://doi.org/10.1371/journal.pone.0343796.",
    "[22] Strobl, C., A.-L. Boulesteix, A. Zeileis, and T. Hothorn, \u201cBias in random forest variable importance measures: Illustrations, sources and a solution,\u201d BMC Bioinformatics, vol. 8, art. 25, 2007. https://doi.org/10.1186/1471-2105-8-25.",
    "[23] Wolpert, D. H., \u201cStacked generalization,\u201d Neural Networks, vol. 5, no. 2, hal. 241\u2013259, 1992. https://doi.org/10.1016/S0893-6080(05)80023-1.",
    "[24] World Health Organization, WHO Child Growth Standards: Length/Height-for-Age, Weight-for-Age, Weight-for-Length, Weight-for-Height and Body Mass Index-for-Age: Methods and Development, Geneva: World Health Organization, 2006."
]

replacements = [
    (r'\(Sinharoy et al\.,?\s*2026;\s*Ndagijimana et al\.,?\s*2023\)', '[21], [15]'),
    (r'\(Bitew et al\.,?\s*2022;\s*Mulyaningsih et al\.,?\s*2021\)', '[5], [14]'),
    (r'\(Hendy et al\.,?\s*2025;\s*Pratiwi et al\.,?\s*2021\)', '[11], [16]'),
    (r'\(Kementerian Kesehatan Republik Indonesia,?\s*2020;\s*World Health Organization,?\s*2006\)', '[12], [24]'),
    (r'\(Sinharoy et al\.,?\s*2026;\s*Ndagijimana et al\.,?\s*2023;\s*Bitew et al\.,?\s*2022\)', '[21], [15], [5]'),
    
    (r'Abdul Goffar et al\.\s*\(2025\)', 'Abdul Goffar et al. [1]'),
    (r'Ayele et al\.\s*\(2025\)', 'Ayele et al. [2]'),
    (r'Banjar et al\.\s*\(2022\)', 'Banjar et al. [3]'),
    (r'Bhavnani et al\.\s*\(2021\)', 'Bhavnani et al. [4]'),
    (r'Bitew et al\.\s*\(2022\)', 'Bitew et al. [5]'),
    (r'Breiman\s*\(2001\)', 'Breiman [6]'),
    (r'Chawla et al\.\s*\(2002\)', 'Chawla et al. [7]'),
    (r'Chen dan Guestrin\s*\(2016\)', 'Chen dan Guestrin [8]'),
    (r'Gustriansyah et al\.\s*\(2024\)', 'Gustriansyah et al. [9]'),
    (r'Hasdyna et al\.\s*\(2024\)', 'Hasdyna et al. [10]'),
    (r'Hendy et al\.\s*\(2025\)', 'Hendy et al. [11]'),
    (r'Mgomezulu et al\.\s*\(2025\)', 'Mgomezulu et al. [13]'),
    (r'Mulyaningsih et al\.\s*\(2021\)', 'Mulyaningsih et al. [14]'),
    (r'Ndagijimana et al\.\s*\(2023\)', 'Ndagijimana et al. [15]'),
    (r'Pratiwi et al\.\s*\(2021\)', 'Pratiwi et al. [16]'),
    (r'Puspita dan Kartikasari\s*\(2024\)', 'Puspita dan Kartikasari [17]'),
    (r'Religia et al\.\s*\(2021\)', 'Religia et al. [18]'),
    (r'Shen et al\.\s*\(2023\)', 'Shen et al. [19]'),
    (r'Sinaga et al\.\s*\(2026\)', 'Sinaga et al. [20]'),
    (r'Sinharoy et al\.\s*\(2026\)', 'Sinharoy et al. [21]'),
    (r'Strobl et al\.\s*\(2007\)', 'Strobl et al. [22]'),
    (r'Wolpert\s*\(1992\)', 'Wolpert [23]'),

    (r'\(Abdul Goffar et al\.,?\s*2025\)', '[1]'),
    (r'\(Ayele et al\.,?\s*2025\)', '[2]'),
    (r'\(Banjar et al\.,?\s*2022\)', '[3]'),
    (r'\(Bhavnani et al\.,?\s*2021\)', '[4]'),
    (r'\(Bitew et al\.,?\s*2022\)', '[5]'),
    (r'\(Breiman,?\s*2001\)', '[6]'),
    (r'\(Chawla et al\.,?\s*2002\)', '[7]'),
    (r'\(Chen dan Guestrin,?\s*2016\)', '[8]'),
    (r'\(Gustriansyah et al\.,?\s*2024\)', '[9]'),
    (r'\(Hasdyna et al\.,?\s*2024\)', '[10]'),
    (r'\(Hendy et al\.,?\s*2025\)', '[11]'),
    (r'\(Kementerian Kesehatan Republik Indonesia,?\s*2020\)', '[12]'),
    (r'\(Mgomezulu et al\.,?\s*2025\)', '[13]'),
    (r'\(Mulyaningsih et al\.,?\s*2021\)', '[14]'),
    (r'\(Ndagijimana et al\.,?\s*2023\)', '[15]'),
    (r'\(Pratiwi et al\.,?\s*2021\)', '[16]'),
    (r'\(Puspita dan Kartikasari,?\s*2024\)', '[17]'),
    (r'\(Religia et al\.,?\s*2021\)', '[18]'),
    (r'\(Shen et al\.,?\s*2023\)', '[19]'),
    (r'\(Sinaga et al\.,?\s*2026\)', '[20]'),
    (r'\(Sinharoy et al\.,?\s*2026\)', '[21]'),
    (r'\(Strobl et al\.,?\s*2007\)', '[22]'),
    (r'\(Wolpert,?\s*1992\)', '[23]'),
    (r'\(World Health Organization,?\s*2006\)', '[24]')
]

# Find DAFTAR PUSTAKA paragraph
bib_p = None
for p in doc.paragraphs:
    if p.text.strip() == "DAFTAR PUSTAKA":
        bib_p = p
        break

# Process all paragraphs before DAFTAR PUSTAKA
for p in doc.paragraphs:
    if p == bib_p:
        break
    
    text = p.text.strip()
    # Check chapter titles (Gunadarma standard: Latin numerals, 14pt bold center)
    if "BAB I" in text or "PENDAHULUAN" in text and len(text) < 25:
        p.text = "1. PENDAHULUAN"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(14)
            r.font.bold = True
        continue
    elif "BAB II" in text or "TINJAUAN PUSTAKA" in text and len(text) < 25:
        p.text = "2. TINJAUAN PUSTAKA"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(14)
            r.font.bold = True
        continue
    elif "BAB III" in text or "METODOLOGI PENELITIAN" in text and len(text) < 30:
        p.text = "3. METODE PENELITIAN"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(14)
            r.font.bold = True
        continue

    # Subheadings
    if text == "1.1 Latar Belakang Masalah":
        p.text = "1.1 Latar Belakang"
    elif text == "1.5 Manfaat Penelitian":
        p.text = "1.5 Metode Penelitian"
    
    # Replace citations
    cur = p.text
    for pat, rep in replacements:
        cur = re.sub(pat, rep, cur)

    # Subbab 1.5 Gunadarma content
    if text.startswith("Penelitian ini diharapkan dapat memberikan manfaat"):
        cur = ("Metode penelitian yang diterapkan dalam skripsi ini mengadopsi siklus pengembangan machine learning terapan "
               "yang dirancang secara sistematis ke dalam lima tahapan utama: (1) Pengumpulan dataset balita usia 0\u201359 bulan (1.000 sampel) "
               "dengan parameter antropometri dan riwayat biologis kelahiran sesuai standar Permenkes RI No. 2 Tahun 2020 dan WHO 2006; "
               "(2) Rekayasa prapemrosesan data yang meliputi pembersihan data, penanganan nilai hilang dengan imputasi median data latih, "
               "serta standardisasi skala fitur numerik via StandardScaler; (3) Pembagian partisi data secara berstrata (Stratified Train-Test Split 80:20) "
               "dan penanganan ketimpangan kelas target menggunakan teknik SMOTE-NC yang dienkapsulasi murni di dalam pipeline validasi silang pada data latih; "
               "(4) Pelatihan dan penyesuaian hyperparameter model komparatif Random Forest Classifier dan XGBoost Classifier melalui GridSearchCV "
               "(Stratified 5-Fold Cross-Validation), serta perancangan model gabungan Stacking Ensemble Learning dengan Meta-Learner Logistic Regression; "
               "dan (5) Evaluasi kinerja model secara komprehensif pada data uji 20% yang diisolasi ketat sejak awal menggunakan metrik Confusion Matrix, "
               "Accuracy, Macro Precision, Macro Recall, Macro F1-Score, ROC-AUC, serta analisis signifikansi Permutation Feature Importance.")
    elif text.startswith("Manfaat Teoretis") or text.startswith("Manfaat Praktis") or text.startswith("Bagi Kader Posyandu") or text.startswith("Bagi Pengambil Kebijakan") or text.startswith("Bagi Orang Tua Balita"):
        cur = ""

    # Center Gambar 3.1
    if "Gambar 3.1" in cur or "Diagram Alir Kerangka Kerja Penelitian" in cur:
        cur = "Gambar 3.1. Diagram Alir Kerangka Kerja Penelitian"
        p.text = cur
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
        continue

    # Center Tabel 3.1
    if "Tabel 3.1" in cur:
        p.text = cur
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.bold = True
        continue

    if cur != p.text:
        p.text = cur

    # Apply typography: Times New Roman, 1.5 line spacing, Justify
    if p.style.name.startswith("Heading"):
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.font.bold = True
    else:
        p.paragraph_format.line_spacing = 1.5
        if len(p.text.strip()) > 50:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)

# Remove paragraphs after DAFTAR PUSTAKA and re-add them
if bib_p:
    bib_p.text = "DAFTAR PUSTAKA"
    bib_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in bib_p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.bold = True

    # Remove all subsequent sibling elements in XML
    curr = bib_p._element.getnext()
    while curr is not None:
        nxt = curr.getnext()
        curr.getparent().remove(curr)
        curr = nxt
    
    # Add newly formatted Gunadarma entries
    for entry in gunadarma_bib:
        new_p = doc.add_paragraph()
        new_p.paragraph_format.line_spacing = 1.0  # Spasi 1 per entri
        new_p.paragraph_format.space_after = Pt(8)  # Jarak antar entri
        new_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = new_p.add_run(entry)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

# Clean empty paragraphs
for p in list(doc.paragraphs):
    if p != bib_p and not p.text.strip() and not p._element.xpath('.//a:blip'):
        p._element.getparent().remove(p._element)

doc.save(r'c:\xampp\src\SKRIPSI\Skripsi_Bab1-3_Revisi_Final.docx')
print("Successfully updated Skripsi_Bab1-3_Revisi_Final.docx!")
