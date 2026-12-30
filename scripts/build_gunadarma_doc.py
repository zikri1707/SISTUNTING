import docx
from docx.shared import Cm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import re
import os

# Read doc_current.md
with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\doc_current.md', 'r', encoding='utf-8') as f:
    raw_md = f.read()

# Separate bibliography
bib_split = raw_md.split('## **DAFTAR PUSTAKA**')
if len(bib_split) < 2:
    bib_split = raw_md.split('DAFTAR PUSTAKA')
body_md = bib_split[0]

# Standard Gunadarma Bibliography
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

# Citations mapping
replacements = [
    (r'\(Sinharoy et al\.,?\s*2026;\s*Ndagijimana et al\.,?\s*2023\)', '[21], [15]'),
    (r'\(Bitew, Sparks dan Nyarko 2022;\s*Mulyaningsih et al\.,?\s*2021\)', '[5], [14]'),
    (r'\(Bitew et al\.,?\s*2022;\s*Mulyaningsih et al\.,?\s*2021\)', '[5], [14]'),
    (r'\(Hendy et al\.,?\s*2025;\s*Pratiwi, Pramono dan Hardaningsih 2021\)', '[11], [16]'),
    (r'\(Hendy et al\.,?\s*2025;\s*Pratiwi et al\.,?\s*2021\)', '[11], [16]'),
    (r'\(Kementerian Kesehatan Republik Indonesia,?\s*2020;\s*World Health Organization,?\s*2006\)', '[12], [24]'),
    (r'\(Sinharoy et al\.,?\s*2026;\s*Ndagijimana et al\.,?\s*2023;\s*Bitew, Sparks dan Nyarko 2022\)', '[21], [15], [5]'),
    
    (r'Abdul Goffar, Eliviani dan Ayu Wulandhari\s*\(2025\)', 'Abdul Goffar et al. [1]'),
    (r'Abdul Goffar et al\.\s*\(2025\)', 'Abdul Goffar et al. [1]'),
    (r'Ayele et al\.\s*\(2025\)', 'Ayele et al. [2]'),
    (r'Banjar et al\.\s*\(2022\)', 'Banjar et al. [3]'),
    (r'Bhavnani et al\.\s*\(2021\)', 'Bhavnani et al. [4]'),
    (r'Bitew, Sparks dan Nyarko\s*\(2022\)', 'Bitew et al. [5]'),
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
    (r'Pratiwi, Pramono dan Hardaningsih\s*\(2021\)', 'Pratiwi et al. [16]'),
    (r'Pratiwi et al\.\s*\(2021\)', 'Pratiwi et al. [16]'),
    (r'Puspita dan Kartikasari\s*\(2024\)', 'Puspita dan Kartikasari [17]'),
    (r'Religia, Nugroho dan Hadikristanto\s*\(2021\)', 'Religia et al. [18]'),
    (r'Religia et al\.\s*\(2021\)', 'Religia et al. [18]'),
    (r'Shen, Zhao dan Jiang\s*\(2023\)', 'Shen et al. [19]'),
    (r'Shen et al\.\s*\(2023\)', 'Shen et al. [19]'),
    (r'Sinaga, Hayati dan Rahayu\s*\(2026\)', 'Sinaga et al. [20]'),
    (r'Sinaga et al\.\s*\(2026\)', 'Sinaga et al. [20]'),
    (r'Sinharoy et al\.\s*\(2026\)', 'Sinharoy et al. [21]'),
    (r'Strobl et al\.\s*\(2007\)', 'Strobl et al. [22]'),
    (r'Wolpert\s*\(1992\)', 'Wolpert [23]'),

    (r'\(Abdul Goffar, Eliviani dan Ayu Wulandhari 2025\)', '[1]'),
    (r'\(Abdul Goffar et al\.,?\s*2025\)', '[1]'),
    (r'\(Ayele et al\.,?\s*2025\)', '[2]'),
    (r'\(Banjar et al\.,?\s*2022\)', '[3]'),
    (r'\(Bhavnani et al\.,?\s*2021\)', '[4]'),
    (r'\(Bitew, Sparks dan Nyarko 2022\)', '[5]'),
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
    (r'\(Pratiwi, Pramono dan Hardaningsih 2021\)', '[16]'),
    (r'\(Pratiwi et al\.,?\s*2021\)', '[16]'),
    (r'\(Puspita dan Kartikasari,?\s*2024\)', '[17]'),
    (r'\(Religia, Nugroho dan Hadikristanto 2021\)', '[18]'),
    (r'\(Religia et al\.,?\s*2021\)', '[18]'),
    (r'\(Shen, Zhao dan Jiang 2023\)', '[19]'),
    (r'\(Shen et al\.,?\s*2023\)', '[19]'),
    (r'\(Sinaga, Hayati dan Rahayu 2026\)', '[20]'),
    (r'\(Sinaga et al\.,?\s*2026\)', '[20]'),
    (r'\(Sinharoy et al\.,?\s*2026\)', '[21]'),
    (r'\(Strobl et al\.,?\s*2007\)', '[22]'),
    (r'\(Wolpert,?\s*1992\)', '[23]'),
    (r'\(World Health Organization,?\s*2006\)', '[24]')
]

# Apply citation replacements to body
for pat, rep in replacements:
    body_md = re.sub(pat, rep, body_md)

# Clean up markdown formatting artifacts
body_md = body_md.replace(r'\_', '_').replace(r'\-', '-').replace(r'\:', ':')

# Headings mapping
headings_map = {
    '# **BAB 1**  **INTRODUCTION**': '1. PENDAHULUAN',
    '# BAB 1  **INTRODUCTION**': '1. PENDAHULUAN',
    '# BAB 1 INTRODUCTION': '1. PENDAHULUAN',
    '### **1.1 Background**': '1.1 Latar Belakang',
    '### 1.1 Background': '1.1 Latar Belakang',
    '### **1.2 Research Questions**': '1.2 Rumusan Masalah',
    '### 1.2 Research Questions': '1.2 Rumusan Masalah',
    '### **1.3 Research Scope**': '1.3 Batasan Masalah',
    '### 1.3 Research Scope': '1.3 Batasan Masalah',
    '### **1.4 Research Objectives**': '1.4 Tujuan Penelitian',
    '### 1.4 Research Objectives': '1.4 Tujuan Penelitian',
    '### **1.5 Writing Structure**': '1.6 Sistematika Penulisan',
    '### 1.5 Writing Structure': '1.6 Sistematika Penulisan',
    '## **BAB II**  **TINJAUAN PUSTAKA**': '2. TINJAUAN PUSTAKA',
    '## BAB II  **TINJAUAN PUSTAKA**': '2. TINJAUAN PUSTAKA',
    '## BAB II TINJAUAN PUSTAKA': '2. TINJAUAN PUSTAKA',
    '## **BAB III**  **METODOLOGI PENELITIAN**': '3. METODE PENELITIAN',
    '## BAB III  **METODOLOGI PENELITIAN**': '3. METODE PENELITIAN',
    '## BAB III METODOLOGI PENELITIAN': '3. METODE PENELITIAN',
}

for k, v in headings_map.items():
    body_md = body_md.replace(k, v)

# Gunadarma subbab 1.5 Metode Penelitian text
metode_1_5 = """### 1.5 Metode Penelitian

Metode penelitian yang diterapkan dalam penyusunan skripsi ini dirancang secara sistematis dengan mengadopsi siklus pengembangan model machine learning terapan, yang mencakup lima tahapan utama:
1. Pengumpulan Data: Menggunakan dataset balita usia 0 hingga 59 bulan sebanyak 1.000 sampel yang merepresentasikan parameter buku KIA dan pencatatan e-PPGBM sesuai standar Permenkes No. 2 Tahun 2020 dan acuan pertumbuhan WHO 2006.
2. Prapemrosesan Data dan Penyeimbangan Kelas: Melakukan pembersihan data, penanganan nilai hilang dengan imputasi median data latih, standardisasi fitur numerik menggunakan StandardScaler, serta penyeimbangan distribusi kelas target minoritas menggunakan teknik SMOTE-NC yang dienkapsulasi ketat di dalam pipeline lipatan validasi silang guna mencegah kebocoran informasi (data leakage).
3. Pembagian Partisi Data: Menerapkan Stratified Train-Test Split dengan proporsi 80% data latih (800 sampel) untuk proses pembelajaran dan optimasi hyperparameter, serta 20% data uji (200 sampel) yang diisolasi ketat untuk evaluasi performa akhir.
4. Pelatihan Model Komparatif dan Stacking Ensemble: Membangun model klasifikasi berbasis pohon keputusan, yaitu Random Forest Classifier (bagging) dan XGBoost Classifier (boosting) sebagai model pembelajar dasar (base learners), serta menggabungkan keduanya ke dalam arsitektur Stacking Ensemble Learning dengan Meta-Learner Logistic Regression.
5. Optimasi Hyperparameter dan Evaluasi Kinerja: Melakukan penyetelan hyperparameter melalui GridSearchCV berbasis Stratified 5-Fold Cross-Validation, serta menguji generalisasi model pada data uji independen menggunakan metrik Confusion Matrix, Accuracy, Macro Precision, Macro Recall, Macro F1-Score, Multi-class ROC-AUC, dan analisis signifikansi Permutation Feature Importance.

"""

# Insert 1.5 before 1.6
body_md = body_md.replace('1.6 Sistematika Penulisan', metode_1_5 + '### 1.6 Sistematika Penulisan')

print("Body markdown updated successfully with Gunadarma standards!")
with open(r'c:\xampp\src\SKRIPSI\gunadarma_doc.md', 'w', encoding='utf-8') as f:
    f.write(body_md + "\n\n## DAFTAR PUSTAKA\n\n" + "\n\n".join(gunadarma_bib))
print("Saved to c:\\xampp\\src\\SKRIPSI\\gunadarma_doc.md")
