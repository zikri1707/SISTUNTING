# BAB IV
HASIL DAN PEMBAHASAN

## 4.1 Deskripsi dan Karakteristik Data Penelitian

### 4.1.1 Sebaran Data Antropometri dan Riwayat Kelahiran
Penelitian ini menggunakan dataset simulasi representatif sebanyak 1.000 sampel balita yang dibangkitkan mengacu pada kurva baku WHO Child Growth Standards 2006 dan regulasi antropometri anak Permenkes RI No. 2 Tahun 2020. Data mencakup dua domain variabel prediktor utama: riwayat kelahiran (berat badan lahir, panjang badan lahir, dan status pemberian Air Susu Ibu/ASI eksklusif) serta pengukuran antropometri terkini (umur dalam bulan, jenis kelamin, berat badan saat ini, dan tinggi badan saat ini). Variabel administratif `id_balita` dikeluarkan dari matriks komputasi pemodelan.

Perangkat lunak yang digunakan dalam seluruh rangkaian eksperimen ini mencakup Python versi 3.12.0, pustaka *machine learning* scikit-learn versi 1.9.1, xgboost versi 3.4.1, dan imbalanced-learn versi 0.14.2. Sebaran statistik deskriptif variabel numerik pada dataset disajikan pada Tabel 4.1.

**Tabel 4.1 Statistik Deskriptif Variabel Numerik Penelitian ($N = 1.000$)**

| Nama Variabel | Rata-rata | Deviasi Standar | Minimum | Kuartil 1 (Q1) | Median | Kuartil 3 (Q3) | Maksimum | Satuan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Umur Balita | 30,27 | 16,95 | 1,00 | 15,75 | 30,00 | 45,00 | 59,00 | Bulan |
| Berat Badan Lahir (BBL) | 3,06 | 0,48 | 1,60 | 2,74 | 3,08 | 3,38 | 4,30 | Kilogram (kg) |
| Panjang Badan Lahir (PBL) | 48,93 | 2,12 | 40,00 | 47,50 | 49,00 | 50,40 | 54,00 | Sentimeter (cm) |
| Berat Badan Saat Ini | 12,36 | 3,85 | 2,80 | 9,40 | 12,40 | 15,10 | 23,80 | Kilogram (kg) |
| Tinggi Badan Saat Ini | 88,41 | 14,08 | 48,60 | 77,50 | 89,15 | 99,80 | 117,80 | Sentimeter (cm) |

Sebagaimana tertera pada Tabel 4.1, meskipun ruang lingkup populasi balita secara administratif mencakup rentang 0 hingga 59 bulan, data sampel empiris yang terkumpul memiliki nilai umur minimum 1,00 bulan dan maksimum 59,00 bulan dengan nilai tengah median 30,00 bulan. Variabel kategorik yang merepresentasikan karakteristik biologis dan riwayat pengasuhan perinatal disajikan pada Tabel 4.2.

**Tabel 4.2 Distribusi Frekuensi Variabel Kategorik Penelitian ($N = 1.000$)**

| Variabel Kategorik | Kategori Nilai | Kode Biner | Frekuensi ($n$) | Persentase (%) |
| :--- | :--- | :---: | :---: | :---: |
| Jenis Kelamin | Laki-laki | 0 | 512 | 51,20% |
| Jenis Kelamin | Perempuan | 1 | 488 | 48,80% |
| Riwayat ASI Eksklusif | Tidak Diberikan (< 6 Bulan) | 0 | 468 | 46,80% |
| Riwayat ASI Eksklusif | Diberikan Penuh (≥ 6 Bulan) | 1 | 532 | 53,20% |

Distribusi jenis kelamin menunjukkan proporsi yang seimbang antara laki-laki (51,20%) dan perempuan (48,80%). Sementara itu, proporsi balita yang tidak menerima ASI eksklusif tercatat sebesar 46,80%, mencerminkan parameter defisit gizi awal yang dialokasikan dalam simulasi.

### 4.1.2 Analisis Distribusi Kelas Target dan Ketimpangan Data (Imbalanced Dataset)
Sesuai dengan ruang lingkup metodologi di Bab 3, evaluasi klasifikasi status gizi mencakup tiga indeks antropometri standar: Tinggi Badan menurut Umur (TB/U), Berat Badan menurut Tinggi Badan (BB/TB), dan Berat Badan menurut Umur (BB/U). Sebaran frekuensi masing-masing kelas target sebelum pembagian partisi data disajikan pada Tabel 4.3.

**Tabel 4.3 Distribusi Kelas Sampel pada Tiga Indeks Antropometri ($N = 1.000$)**

| Indeks Antropometri | Kategori Kelas Target | Jumlah Sampel ($n$) | Proporsi (%) | Status Operasional Kelas |
| :--- | :--- | :---: | :---: | :--- |
| **TB/U** (Status Stunting) | Normal | 815 | 81,50% | Kelas Mayoritas |
| | Pendek (*Stunted*) | 99 | 9,90% | Kelas Minoritas 1 |
| | Sangat Pendek (*Severely Stunted*) | 86 | 8,60% | Kelas Minoritas 2 |
| | Tinggi | 0 | 0,00% | Dikeluarkan (0 sampel) |
| **BB/TB** (Status Wasting) | Gizi Baik | 789 | 78,90% | Kelas Mayoritas |
| | Gizi Kurang | 135 | 13,50% | Kelas Minoritas 1 |
| | Berisiko Gizi Lebih / Gizi Lebih | 53 | 5,30% | Kelas Minoritas 2 (Digabung) |
| | Gizi Buruk | 23 | 2,30% | Kelas Minoritas 3 |
| **BB/U** (Status Berat Badan) | Berat Badan Normal | 856 | 85,60% | Kelas Mayoritas |
| | Berat Badan Kurang | 114 | 11,40% | Kelas Minoritas 1 |
| | Risiko Berat Badan Lebih | 18 | 1,80% | Kelas Minoritas 2 |
| | Berat Badan Sangat Kurang | 12 | 1,20% | Kelas Minoritas 3 |

Berdasarkan Tabel 4.3, ketimpangan data tampak nyata pada ketiga indeks. Pada target utama TB/U, kelas mayoritas *Normal* (815 sampel) berbanding total kelas minoritas stunting (185 sampel, gabungan *Stunted* dan *Severely Stunted*) memiliki rasio ketimpangan sebesar **4,4 : 1**. Apabila dibandingkan terhadap masing-masing kelas minoritas secara terpisah, rasio ketimpangan tercatat sebesar **8,2 : 1** terhadap kelas *Stunted* (815 : 99) dan **9,5 : 1** terhadap kelas *Severely Stunted* (815 : 86). Ketimpangan yang lebih ekstrem ditemukan pada target BB/TB dan BB/U, di mana kelas minoritas terdalam hanya mencakup 23 sampel (2,30% pada Gizi Buruk) dan 12 sampel (1,20% pada BB Sangat Kurang).

Pada target BB/TB, kategori *Gizi Lebih* hanya memiliki 2 sampel empiris. Sesuai batasan metodologis Bab 3.7 mengenai penanganan kelas sangat langka, kategori *Gizi Lebih* (2 sampel) digabungkan ke dalam kategori *Berisiko Gizi Lebih* (51 sampel) sehingga membentuk kelas operasional gabungan beranggotakan 53 sampel (5,30%). Penggabungan ini diperlukan secara teknis agar partisi validasi silang 5-lipatan (*5-Fold Cross Validation*) dapat dijalankan secara terstratifikasi tanpa memicu galat ketiadaan sampel pada lipatan tertentu.

Perlu ditegaskan bahwa proporsi total stunting sebesar 18,50% (gabungan 9,90% *Stunted* dan 8,60% *Severely Stunted*) merupakan luaran dari perhitungan formula Z-score WHO terhadap parameter fisik simulasi. Angka ini tidak sama dengan parameter probabilitas alokasi risiko perinatal awal (22,00%), dan tidak dimaksudkan sebagai estimasi epidemiologis riil stunting nasional, melainkan mencerminkan distribusi empiris dari lingkungan simulasi yang terkendali.

### 4.1.3 Hasil Penyeimbangan Data Menggunakan SMOTE-NC
Untuk mencegah kebocoran data (*data leakage*), dataset dipartisi terlebih dahulu menjadi 80% data latih (800 sampel) dan 20% data uji (200 sampel) menggunakan metode *Stratified Train-Test Split* dengan `random_state = 42`. Proses penyeimbangan data menggunakan Synthetic Minority Over-sampling Technique for Nominal and Continuous (SMOTE-NC) hanya diterapkan pada data latih, dengan mengidentifikasi kolom `jenis_kelamin` (indeks 0) dan `asi_eksklusif` (indeks 4) sebagai fitur kategorik biner. Parameter tetangga terdekat ditetapkan sebesar $k = 5$ (sesuai spesifikasi Bab 3.4). Perubahan sebaran frekuensi kelas data latih sebelum dan sesudah penyeimbangan disajikan pada Tabel 4.4.

**Tabel 4.4 Distribusi Kelas Data Latih Sebelum dan Sesudah Penerapan SMOTE-NC ($N_{\text{train}} = 800$)**

| Indeks | Label Kelas | Sebelum SMOTE-NC ($n$) | Sesudah SMOTE-NC ($n$) | Jumlah Sampel Sintetis |
| :--- | :--- | :---: | :---: | :---: |
| **TB/U** | Normal | 652 | 652 | 0 |
| | Stunted | 79 | 652 | +573 |
| | Severely Stunted | 69 | 652 | +583 |
| | **Total Sampel Latih TB/U** | **800** | **1.956** | **+1.156** |
| **BB/TB** | Gizi Baik | 631 | 631 | 0 |
| | Gizi Kurang | 108 | 631 | +523 |
| | Berisiko Gizi Lebih / Lebih | 42 | 631 | +589 |
| | Gizi Buruk | 19 | 631 | +612 |
| | **Total Sampel Latih BB/TB** | **800** | **2.524** | **+1.724** |
| **BB/U** | Berat Badan Normal | 685 | 685 | 0 |
| | Berat Badan Kurang | 91 | 685 | +594 |
| | Risiko Berat Badan Lebih | 14 | 685 | +671 |
| | Berat Badan Sangat Kurang | 10 | 685 | +675 |
| | **Total Sampel Latih BB/U** | **800** | **2.740** | **+1.940** |

Melalui penerapan SMOTE-NC di dalam pipeline data latih, seluruh kelas minoritas pada ketiga indeks disintesis hingga mencapai frekuensi yang setara dengan kelas mayoritas masing-masing. Data uji sebanyak 200 sampel diisolasi secara ketat dan tetap mempertahankan proporsi kelas aslinya guna menguji performa generalisasi model pada distribusi populasi riil.

---

## 4.2 Hasil Eksperimen dan Pelatihan Model

### 4.2.1 Skenario Pengujian Komparatif dan Optimasi Hyperparameter
Eksperimen pelatihan dilakukan melalui dua skenario utama untuk setiap algoritma:
1. **Skenario A (Baseline Tanpa SMOTE):** Model dilatih langsung pada data latih asli (800 sampel) tanpa penyeimbangan kelas.
2. **Skenario B (Proposed Method dengan SMOTE-NC):** Model dilatih pada data latih yang diseimbangkan menggunakan SMOTE-NC di dalam pipeline validasi silang.

Penyetelan hyperparameter terbaik dievaluasi melalui *GridSearchCV* pada data latih dengan 5-Fold Stratified Cross Validation (metrik optimasi: `scoring='f1_macro'`). Parameter optimal yang dihasilkan disajikan pada Tabel 4.5.

**Tabel 4.5 Konfigurasi Hyperparameter Optimal Hasil Optimasi Grid Search**

| Model Algoritma | Nama Hyperparameter | Ruang Pencarian (*Search Space*) | Nilai Parameter Terpilih |
| :--- | :--- | :--- | :--- |
| **Random Forest** | `n_estimators` | [50, 100, 200] | 100 |
| | `max_depth` | [5, 8, 10, None] | 8 |
| | `min_samples_split`| [2, 5, 10] | 2 |
| | `criterion` | ['gini', 'entropy'] | 'gini' |
| **XGBoost** | `n_estimators` | [50, 100, 200] | 100 |
| | `learning_rate` | [0.01, 0.05, 0.08, 0.1] | 0,08 |
| | `max_depth` | [3, 5, 7] | 5 |
| | `subsample` | [0.8, 1.0] | 0,80 |
| | `eval_metric` | ['mlogloss'] | 'mlogloss' |
| **Meta-Learner** | Model Algoritma | Logistic Regression | Logistic Regression |
| *(Stacking)* | `solver` & `max_iter`| ['lbfgs'], max_iter = 500 | 'lbfgs', 500 |
| | `C` (Regularisasi) | 1,0 (Fixed) | 1,0 |
| | `cv` internal | Stratified 5-Fold CV | 5-Fold Stratified |

### 4.2.2 Perbandingan Kinerja Klasifikasi pada Tiga Indeks Antropometri (18 Eksperimen)
Pengujian komparatif dijalankan secara terpisah pada ketiga indeks antropometri (TB/U, BB/TB, dan BB/U). Seluruh metrik evaluasi dihitung secara empiris dari satu set prediksi yang seragam: stabilitas pelatihan dilaporkan melalui rata-rata $\pm$ standar deviasi validasi silang 5-lipatan pada data latih ($\text{CV Mean} \pm \text{SD}$), sedangkan performa akhir diuji pada 200 sampel data uji independen. Rangkuman hasil komparasi 18 eksperimen disajikan pada Tabel 4.6.

**Tabel 4.6 Hasil Evaluasi Kinerja Komparatif Model Klasifikasi pada Tiga Indeks Antropometri (18 Eksperimen)**

| Indeks Target | Skenario Pengujian | Model Algoritma | CV Akurasi (Mean ± SD) | CV Macro F1 (Mean ± SD) | Test Akurasi | Test Macro Precision | Test Macro Recall | Test Macro F1 | Test ROC-AUC (OvR) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **TB/U** | **Skenario A** | Random Forest | 0,8625 ± 0,0168 | 0,5950 ± 0,0628 | 89,00% | 65,53% | 64,19% | 64,12% | 0,9625 |
| *(Stunting)* | *(Tanpa SMOTE)* | XGBoost | 0,8675 ± 0,0083 | 0,6129 ± 0,0245 | 92,00% | 76,15% | 75,66% | 75,78% | 0,9795 |
| | | Stacking Ensemble | 0,8588 ± 0,0075 | 0,5649 ± 0,0233 | 91,00% | 73,16% | 71,45% | 71,13% | 0,9703 |
| | **Skenario B** | Random Forest | 0,9039 ± 0,0041 | 0,9041 ± 0,0043 | 89,50% | 68,85% | 72,29% | 69,39% | 0,9590 |
| | *(SMOTE-NC)* | XGBoost | 0,9407 ± 0,0052 | 0,9408 ± 0,0051 | 92,00% | 76,55% | 80,34% | 78,02% | 0,9838 |
| | | Stacking Ensemble | 0,9392 ± 0,0052 | 0,9393 ± 0,0051 | 92,00% | 76,55% | 80,34% | 78,02% | 0,9794 |
| **BB/TB** | **Skenario A** | Random Forest | 0,8538 ± 0,0102 | 0,5907 ± 0,0827 | 87,00% | 60,05% | 52,50% | 55,36% | 0,9420 |
| *(Wasting)* | *(Tanpa SMOTE)* | XGBoost | 0,9025 ± 0,0146 | 0,7545 ± 0,0296 | 90,00% | 79,37% | 74,61% | 76,12% | 0,9597 |
| | | Stacking Ensemble | 0,9000 ± 0,0119 | 0,7536 ± 0,0254 | 91,00% | 83,74% | 76,46% | 79,56% | 0,9568 |
| | **Skenario B** | Random Forest | 0,9303 ± 0,0080 | 0,9296 ± 0,0080 | 83,00% | 59,29% | 77,39% | 65,24% | 0,9314 |
| | *(SMOTE-NC)* | XGBoost | 0,9612 ± 0,0126 | 0,9610 ± 0,0126 | 93,50% | 80,71% | 87,25% | 83,60% | 0,9631 |
| | | Stacking Ensemble | 0,9643 ± 0,0097 | 0,9643 ± 0,0097 | 93,50% | 83,34% | 85,90% | 84,47% | 0,9576 |
| **BB/U** | **Skenario A** | Random Forest | 0,8938 ± 0,0088 | 0,3984 ± 0,0108 | 89,50% | 40,59% | 37,46% | 38,65% | 0,8574 |
| *(Underweight)*| *(Tanpa SMOTE)* | XGBoost | 0,9125 ± 0,0131 | 0,4477 ± 0,0654 | 90,50% | 41,30% | 40,57% | 40,90% | 0,8510 |
| | | Stacking Ensemble | 0,9050 ± 0,0183 | 0,4026 ± 0,0237 | 91,50% | 42,37% | 41,81% | 42,04% | 0,8593 |
| | **Skenario B** | Random Forest | 0,9230 ± 0,0145 | 0,9219 ± 0,0148 | 83,50% | 41,13% | 39,47% | 40,27% | 0,7792 |
| | *(SMOTE-NC)* | XGBoost | 0,9580 ± 0,0085 | 0,9575 ± 0,0087 | 86,00% | 40,38% | 39,26% | 39,81% | 0,7393 |
| | | Stacking Ensemble | 0,9609 ± 0,0051 | 0,9607 ± 0,0052 | 87,00% | 40,85 | 39,55% | 40,19% | 0,7352 |

Berdasarkan Tabel 4.6, sejumlah temuan empiris penting dapat dianalisis:
1. **Perbandingan Stacking Ensemble dan XGBoost:** Pada target utama penelitian (TB/U), model Stacking Ensemble dan XGBoost berbasis SMOTE-NC menghasilkan performa yang sebanding (*comparable*). Keduanya membukukan akurasi data uji sebesar 92,00% dan Macro F1-Score sebesar 78,02%. Pada metrik ROC-AUC multi-class OvR, XGBoost mencatat skor 0,9838 sedangkan Stacking mencatat skor 0,9794 (selisih marjinal sebesar 0,0044). Dengan demikian, klaim bahwa Stacking Ensemble secara mutlak mengungguli XGBoost tidak didukung oleh data. Stacking Ensemble dipilih untuk analisis detail lanjutan bukan karena keunggulan akurasi yang lebih tinggi, melainkan karena arsitekturnya mampu mengintegrasikan representasi model berbasis *bagging* (Random Forest) dan *boosting* (XGBoost), yang menghasilkan konsistensi probabilitas prediksi yang stabil di seluruh lipatan validasi silang ($\text{CV Macro F1} = 0,9393 \pm 0,0051$).
2. **Dampak SMOTE-NC yang Tidak Seragam:** Penerapan SMOTE-NC terbukti mengindikasikan perbaikan yang nyata pada Macro Recall dan Macro F1 untuk model XGBoost dan Stacking pada indeks TB/U dan BB/TB. Namun, fenomena sebaliknya terjadi pada Random Forest dan indeks BB/U:
   - Pada indeks BB/TB, akurasi data uji Random Forest justru mengalami penurunan dari 87,00% (Skenario A) menjadi 83,00% (Skenario B).
   - Pada indeks BB/U, akurasi data uji Random Forest menurun dari 89,50% menjadi 83,50%, dan XGBoost menurun dari 90,50% menjadi 86,00%.
   Penurunan ini terjadi karena pada ketimpangan kelas yang sangat ekstrem (seperti BB/U dengan kelas minoritas hanya 10–14 sampel), penambahan data sintetis dalam jumlah masif memaksa algoritma pohon keputusan membelah partisi pada instansi sintetis di daerah perbatasan kelas (*boundary*) yang ambigu, sehingga meningkatkan kesalahan klasifikasi positif palsu (*false positive*) pada data uji asli. Temuan ini selaras dengan ulasan kritis Alkhawaldeh (2023) serta kajian Udu et al. (2025) yang menggarisbawahi bahwa oversampling sintetis tidak selalu memberikan jaminan peningkatan performa generalisasi pada data tabular berfitur campuran.
3. **Accuracy Paradox pada Data Tanpa SMOTE:** Pada Skenario A (indeks BB/U), model mencatatkan akurasi data uji yang tampak tinggi (89,50% – 91,50%), namun skor Macro F1-nya sangat rendah (38,65% – 42,04%). Hal ini mencerminkan fenomena *accuracy paradox*, di mana model hanya mempelajari kelas mayoritas (*Berat Badan Normal*, 85,60%) dan gagal mengenali kelas minoritas yang krusial secara medis. Penerapan SMOTE-NC pada data latih berhasil mengangkat performa validasi silang Macro F1 hingga di atas 92%, meskipun pengujian pada data uji tetap menghadapi tantangan keterbatasan sampel minoritas.

### 4.2.3 Detail Evaluasi Model Stacking Ensemble Berbasis SMOTE-NC (Target TB/U)
Fokus utama penelitian ini adalah deteksi status stunting balita (indeks TB/U). Pada bagian ini, kinerja model Stacking Ensemble berbasis SMOTE-NC pada 200 sampel data uji independen dianalisis secara terperinci. Tabel 4.7 menyajikan rincian *Classification Report* per kelas target.

**Tabel 4.7 Rincian Kinerja Per-Kelas Model Stacking Ensemble Berbasis SMOTE-NC pada Data Uji TB/U ($N = 200$)**

| Kategori Status Stunting | Precision | Recall | F1-Score | Jumlah Sampel Aktual (*Support*) |
| :--- | :---: | :---: | :---: | :---: |
| **Normal** | 0,9937 (99,37%) | 0,9632 (96,32%) | 0,9782 (97,82%) | 163 |
| **Severely Stunted** (Sangat Pendek) | 0,6875 (68,75%) | 0,6471 (64,71%) | 0,6667 (66,67%) | 17 |
| **Stunted** (Pendek) | 0,6154 (61,54%) | 0,8000 (80,00%) | 0,6957 (69,57%) | 20 |
| **Akurasi Keseluruhan** | — | — | **0,9200 (92,00%)** | **200** |
| **Rata-rata Makro (Macro Avg)** | **0,7655 (76,55%)** | **0,8034 (80,34%)** | **0,7802 (78,02%)** | **200** |
| **Rata-rata Terbobot (Weighted Avg)**| 0,9298 (92,98%) | 0,9200 (92,00%) | 0,9238 (92,38%) | 200 |

Seluruh angka pada Tabel 4.7 diturunkan secara eksak dari hasil matriks konfusi (*Confusion Matrix*) yang disajikan pada Tabel 4.8.

**Tabel 4.8 Matriks Konfusi (*Confusion Matrix*) Model Stacking Ensemble Berbasis SMOTE-NC ($N = 200$)**

| Status Aktual \ Prediksi Model | Normal (Prediksi) | Severely Stunted (Prediksi) | Stunted (Prediksi) | Total Aktual (*Support*) |
| :--- | :---: | :---: | :---: | :---: |
| **Normal (Aktual)** | **157** | 1 | 5 | 163 |
| **Severely Stunted (Aktual)** | 1 | **11** | 5 | 17 |
| **Stunted (Aktual)** | 0 | 4 | **16** | 20 |
| **Total Prediksi Model** | 158 | 16 | 26 | 200 |

Kesesuaian matematis antara Tabel 4.7 dan Tabel 4.8 dapat diverifikasi sebagai berikut:
- **Akurasi Keseluruhan:** $(157 + 11 + 16) / 200 = 184 / 200 = 0,9200$ (92,00%).
- **Presisi Kelas Severely Stunted:** $11 / (1 + 11 + 4) = 11 / 16 = 0,6875$ (68,75%).
- **Recall Kelas Severely Stunted:** $11 / (1 + 11 + 5) = 11 / 17 = 0,6471$ (64,71%).
- **F1-Score Kelas Severely Stunted:** $2 \times (0,6875 \times 0,6471) / (0,6875 + 0,6471) = 0,6667$ (66,67%).
- **Presisi Kelas Stunted:** $16 / (5 + 5 + 16) = 16 / 26 = 0,6154$ (61,54%).
- **Recall Kelas Stunted:** $16 / (0 + 4 + 16) = 16 / 20 = 0,8000$ (80,00%).
- **Macro Precision:** $(0,9937 + 0,6875 + 0,6154) / 3 = 0,7655$ (76,55%).
- **Macro Recall:** $(0,9632 + 0,6471 + 0,8000) / 3 = 0,8034$ (80,34%).
- **Macro F1-Score:** $(0,9782 + 0,6667 + 0,6957) / 3 = 0,7802$ (78,02%).

Dari sudut pandang operasional penapisan kesehatan, model mampu mendeteksi 16 dari 20 balita *Stunted* (Recall 80,00%) dan 11 dari 17 balita *Severely Stunted* (Recall 64,71%). Hanya terdapat 1 kasus *Severely Stunted* yang terprediksi keliru sebagai *Normal* (*false negative* fatal), sedangkan sebagian besar kesalahan klasifikasi kelas minoritas terjadi antarkelas defisit pertumbuhan (4 sampel *Stunted* diprediksi sebagai *Severely Stunted*, dan 5 sampel *Severely Stunted* diprediksi sebagai *Stunted*). Hal ini mengindikasikan bahwa model memiliki sensitivitas yang memadai dalam memisahkan balita berstatus defisit gizi dari balita berstatus normal.

### 4.2.4 Hasil Uji Signifikansi Statistik McNemar
Untuk memastikan apakah perbedaan performa antar-model pada data uji ($N = 200$) bermakna secara statistik atau sekadar variasi kebetulan, dijalankan uji non-parametrik *McNemar* ($\alpha = 0{,}05$) pada skenario SMOTE-NC dengan koreksi kontinuitas Edwards dan uji eksak binomial. Hasil pengujian dirangkum pada Tabel 4.9.

**Tabel 4.9 Hasil Uji Signifikansi Statistik McNemar pada Skenario SMOTE-NC ($N = 200$)**

| Indeks Target | Pasangan Model yang Diuji | Matriks Kontingensi $[a, b; c, d]$ | Statistik $\chi^2$ | Nilai $p$ ($\chi^2$ / Eksak) | Interpretasi Statistik ($\alpha = 0{,}05$) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **TB/U** | Stacking vs XGBoost | $[184, 0; 0, 16]$ | 0,0000 | 1,0000 / 1,0000 | Tidak signifikan (performa identik) |
| **TB/U** | Stacking vs Random Forest | $[176, 8; 3, 13]$ | 1,4545 | 0,2278 / 0,2266 | Tidak signifikan secara statistik |
| **BB/TB** | Stacking vs XGBoost | $[185, 2; 2, 11]$ | 0,2500 | 0,6171 / 1,0000 | Tidak signifikan (sebanding) |
| **BB/TB** | Stacking vs Random Forest | $[165, 22; 1, 12]$ | 17,3913 | **< 0,0001 / < 0,0001** | **Signifikan** (Stacking unggul nyata) |
| **BB/U** | Stacking vs XGBoost | $[172, 2; 0, 26]$ | 0,5000 | 0,4795 / 0,5000 | Tidak signifikan (sebanding) |
| **BB/U** | Stacking vs Random Forest | $[165, 9; 2, 24]$ | 3,2727 | 0,0704 / 0,0654 | Tidak signifikan ($p > 0{,}05$) |

Hasil uji *McNemar* pada Tabel 4.9 mengonfirmasi secara objektif bahwa pada target TB/U dan BB/U, kinerja *Stacking Ensemble* dan *XGBoost* sebanding tanpa perbedaan signifikan ($p > 0{,}05$). Namun, pada indeks BB/TB dengan SMOTE-NC, *Stacking Ensemble* mengungguli *Random Forest* secara signifikan secara statistik ($\chi^2 = 17{,}3913$, $p < 0{,}0001$), karena mampu menghindari penurunan akurasi akibat distorsi perbatasan kelas sintetis yang dialami oleh *Random Forest* tunggal.

---

## 4.3 Analisis Tingkat Kepentingan Fitur (Feature Importance)

### 4.3.1 Kontribusi Variabel Prediktor Menggunakan Permutation Feature Importance
Sesuai dengan ketentuan metodologis pada Bab 2 dan Bab 3, analisis tingkat kepentingan fitur pada arsitektur Stacking Ensemble tidak menggunakan *Gini importance* (MDI) dari *base learner* tunggal karena metrik tersebut memiliki bias inheren yang menguntungkan fitur kontinu beresolusi tinggi dibandingkan fitur kategorik biner. Evaluasi dijalankan menggunakan metode **Permutation Feature Importance** langsung pada model Stacking Ensemble menggunakan data uji independen ($N = 200$) dengan 10 kali repetisi acak (`random_state = 42`) dengan mengukur penurunan metrik *Macro F1-Score*. Hasil evaluasi disajikan pada Tabel 4.9.

**Tabel 4.9 Hasil Analisis Permutation Feature Importance Model Stacking Ensemble pada Data Uji TB/U**

| Peringkat | Nama Variabel Prediktor | Rata-rata Penurunan Macro F1 (Mean) | Standar Deviasi (SD) | Domain Fitur |
| :---: | :--- | :---: | :---: | :--- |
| 1 | Berat Badan Lahir (`berat_lahir_kg`) | +0,2922 (29,22%) | ± 0,0672 | Riwayat Perinatal |
| 2 | Tinggi Badan Saat Ini (`tinggi_badan_cm`) | +0,1861 (18,61%) | ± 0,0417 | Pengukuran Antropometri Terkini |
| 3 | Umur Balita (`umur_bulan`) | +0,1383 (13,83%) | ± 0,0497 | Demografi / Usia Pertumbuhan |
| 4 | Panjang Badan Lahir (`panjang_lahir_cm`) | +0,1213 (12,13%) | ± 0,0478 | Riwayat Perinatal |
| 5 | Jenis Kelamin (`jenis_kelamin`) | +0,0100 (1,00%) | ± 0,0151 | Demografi Biologis |
| 6 | Berat Badan Saat Ini (`berat_badan_kg`) | -0,0022 (-0,22%) | ± 0,0159 | Pengukuran Antropometri Terkini |
| 7 | Riwayat ASI Eksklusif (`asi_eksklusif`) | -0,0158 (-1,58%) | ± 0,0169 | Riwayat Pengasuhan Perinatal |

Berdasarkan Tabel 4.9, pengacakan nilai `berat_lahir_kg` menyebabkan penurunan performa Macro F1 terbesar yaitu sebesar 0,2922 (29,22%), disusul oleh `tinggi_badan_cm` (18,61%), `umur_bulan` (13,83%), dan `panjang_lahir_cm` (12,13%).

Dua variabel prediktor, yaitu `berat_badan_kg` (-0,22%) dan `asi_eksklusif` (-1,58%), membukukan nilai penurunan Macro F1 mendekati nol atau sedikit negatif. Nilai negatif pada *permutation importance* merupakan fenomena umum dalam pembelajaran mesin yang mengindikasikan bahwa pengacakan fitur tersebut tidak merusak kemampuan prediksi model, atau informasi prediktif yang dikandungnya telah terwakili oleh variabel lain yang berkorelasi kuat (*feature importance dilution*). Dalam konteks ini, variabel `berat_badan_kg` mengalami redundansi informasi dengan `tinggi_badan_cm` dan `berat_lahir_kg`, sedangkan variabel biner `asi_eksklusif` memiliki bobot pembeda yang telah terdistribusi melalui parameter defisit pertumbuhan riwayat lahir lainnya.

### 4.3.2 Pembahasan Variabel Determinan dan Batasan Interpretasi
Tingginya nilai kepentingan prediktif variabel `berat_lahir_kg`, `tinggi_badan_cm`, dan `umur_bulan` dapat dijelaskan melalui dua faktor yang saling melengkapi:
1. **Faktor Formula Z-score (Target Overlap):** Label target status stunting (TB/U) diturunkan secara deterministik dari kombinasi umur, jenis kelamin, dan tinggi badan saat ini mengacu pada tabel rujukan WHO. Oleh karena itu, wajar jika variabel tinggi badan dan umur memberikan kontribusi prediktif yang substansial.
2. **Refleksi Parameter Simulasi Perinatal:** Variabel riwayat lahir (`berat_lahir_kg` dan `panjang_lahir_cm`) menunjukkan kontribusi gabungan yang dominan (41,35%). Perlu ditekankan secara ilmiah bahwa tingginya kontribusi ini mencerminkan struktur pembangkitan data simulasi, di mana 22% sampel balita dialokasikan memiliki risiko perinatal awal (BBLR < 2,5 kg) yang secara matematis diarahkan mengalami perlambatan laju pertambahan tinggi badan. Dengan demikian, temuan ini tidak dapat diklaim sebagai penemuan kausal epidemiologis baru yang secara mandiri "membuktikan" efektivitas teori 1.000 Hari Pertama Kehidupan (HPK), melainkan mengonfirmasi bahwa model *machine learning* berhasil menangkap pola korelasi terprogram yang disematkan dalam dataset simulasi.

---

## 4.4 Analisis Eksperimen Uji Ablasi Fitur (Ablation Study)

### 4.4.1 Kinerja Model Stacking Tanpa Parameter Antropometri Terkini
Salah satu tantangan metodologis utama dalam klasifikasi status gizi berbasis antropometri adalah adanya korelasi langsung (*label leakage / target overlap*) antara fitur ukuran fisik saat ini (tinggi dan berat badan) dengan label kelas target. Untuk menguji daya prediksi riwayat kelahiran secara independen, penelitian ini menjalankan eksperimen ablasi fitur pada model Stacking Ensemble berbasis SMOTE-NC.

Sesuai dengan rancangan metodologi pada Bab 3, eksperimen ablasi ini dijalankan khusus pada model Stacking Ensemble dengan **hanya menyertakan 4 fitur prediktor:** umur balita (`umur_bulan`), riwayat berat lahir (`berat_lahir_kg`), riwayat panjang lahir (`panjang_lahir_cm`), dan riwayat pemberian ASI (`asi_eksklusif`). Fitur `jenis_kelamin`, `berat_badan_kg`, dan `tinggi_badan_cm` dikeluarkan sepenuhnya dari ruang fitur.

Hasil evaluasi eksperimen ablasi pada validasi silang (5-Fold CV) dan pengujian pada data uji independen ($N = 200$) disajikan pada Tabel 4.10.

**Tabel 4.10 Perbandingan Kinerja Model Stacking Ensemble Antara Model Penuh dan Model Ablasi (4 Fitur)**

| Parameter Evaluasi | Model Penuh (7 Fitur Masukan) | Model Ablasi (4 Fitur: Umur, BBL, PBL, ASI) | Selisih Perubahan Performa |
| :--- | :---: | :---: | :---: |
| **Fitur yang Disertakan** | Semua Fitur (Antropometri + Riwayat Lahir) | Umur + Riwayat Perinatal Saja | -3 Fitur (BB, TB, Jenis Kelamin) |
| **CV Akurasi (Mean ± SD)** | 0,9392 ± 0,0052 | 0,8870 ± 0,0067 | -0,0522 (-5,22%) |
| **CV Macro F1 (Mean ± SD)** | 0,9393 ± 0,0051 | 0,8874 ± 0,0067 | -0,0519 (-5,19%) |
| **Akurasi Data Uji** | 92,00% (184/200) | 88,50% (177/200) | -3,50% (-7 sampel) |
| **Macro Precision Data Uji**| 76,55% | 61,76% | -14,79% |
| **Macro Recall Data Uji** | 80,34% | 65,15% | -15,19% |
| **Macro F1-Score Data Uji** | 78,02% | 62,78% | -15,24% |
| **ROC-AUC (OvR Macro)** | 0,9794 | 0,9405 | -0,0389 |

Rincian klasifikasi per kelas pada data uji untuk model ablasi disajikan melalui matriks konfusi pada Tabel 4.11.

**Tabel 4.11 Matriks Konfusi Model Ablasi (4 Fitur) pada Data Uji TB/U ($N = 200$)**

| Status Aktual \ Prediksi Model | Normal (Prediksi) | Severely Stunted (Prediksi) | Stunted (Prediksi) | Total Aktual (*Support*) |
| :--- | :---: | :---: | :---: | :---: |
| **Normal (Aktual)** | **158** | 4 | 1 | 163 |
| **Severely Stunted (Aktual)** | 2 | **4** | 11 | 17 |
| **Stunted (Aktual)** | 0 | 5 | **15** | 20 |
| **Total Prediksi Model** | 160 | 13 | 27 | 200 |

### 4.4.2 Implikasi Praktis Skrining Berbasis Riwayat Kelahiran dan Batasan Deteksi
Berdasarkan data empiris pada Tabel 4.10 dan Tabel 4.11, beberapa interpretasi ilmiah dapat ditarik secara objektif:
1. **Tingkat Akurasi Nominal vs Ketimpangan Kelas:** Model ablasi membukukan akurasi keseluruhan sebesar 88,50% (177 dari 200 sampel terklasifikasi benar). Namun, angka akurasi ini harus dibaca secara kritis: proporsi kelas mayoritas (*Normal*) pada data uji adalah 81,50% (163/200). Menebak seluruh sampel sebagai *Normal* tanpa model prediktif apa pun akan menghasilkan akurasi acuan (*majority class baseline*) sebesar 81,50%. Oleh karena itu, selisih keunggulan model ablasi di atas *baseline* mayoritas sebenarnya adalah sebesar **7,00 poin persentase**.
2. **Sensitivitas pada Kasus Berat:** Pada kategori *Severely Stunted*, model ablasi hanya mampu mendeteksi 4 dari 17 balita aktual (Recall = $4/17 = 23,53\%$, dengan Presisi = $4/13 = 30,77\%$). Sebagian besar kasus *Severely Stunted* (11 sampel) terklasifikasi sebagai *Stunted*, dan 2 sampel lolos sebagai *Normal*.
3. **Kesimpulan Praktis:** Penurunan Macro F1-Score dari 78,02% (model penuh) menjadi 62,78% (model ablasi) mengindikasikan bahwa ketiadaan data pengukuran fisik terkini (panjang/tinggi badan saat ini) menurunkan kemampuan diskriminasi model dalam membedakan derajat keparahan stunting secara presisi. Riwayat kelahiran (BBL, PBL, ASI) dan umur memberikan sinyal prediktif awal yang bermanfaat untuk mendeteksi kecenderungan risiko stunting (Recall kelas *Stunted* mencapai 75,00%), namun data riwayat kelahiran **tidak dapat difungsikan sebagai pengganti pengukuran antropometri langsung di lapangan**. Hasil ini menegaskan pentingnya pemantauan rutin tinggi badan secara berkala di posyandu sebagai instrumen diagnostik definitif.

---

## 4.5 Implementasi Antarmuka Sistem Informasi (Prototipe SI-STUNTING)

### 4.5.1 Arsitektur Prototipe dan Modul Aplikasi Web Streamlit
Sesuai tahap *Deployment* pada metodologi CRISP-DM (Bab 3.4.6), seluruh artefak model *Stacking Ensemble* berbasis SMOTE-NC yang telah dilatih (`model_tbu.joblib`, `model_bbtb.joblib`, `model_bbu.joblib`, dan `model_ablation_tbu.joblib`) beserta *scaler* dan *encoder* diintegrasikan ke dalam prototipe aplikasi web interaktif **SI-STUNTING** menggunakan kerangka kerja **Streamlit 1.66.1**.

Antarmuka aplikasi terdiri atas bilah samping (*sidebar*) informasi metodologis dan empat *tab* fungsional utama:
1. ***Tab* Form Skrining Balita (Multi-Indeks):** Menyediakan dua mode inferensi, yaitu **Mode 1 (Skrining Komprehensif 3 Indeks)** yang memprediksi status TB/U, BB/TB, dan BB/U secara serentak beserta bilah probabilitas kelas, serta **Mode 2 (Skrining Dini Buku KIA — Uji Ablasi 4 Fitur)** untuk proyeksi risiko tanpa data berat dan tinggi badan terkini.
2. ***Tab* Dataset Representatif (1.000 Sampel):** Menyajikan tabel interaktif dataset simulasi beserta distribusi kelas pada ketiga indeks antropometri.
3. ***Tab* Evaluasi Model & *Feature Importance*:** Menampilkan tabel evaluasi 18 eksperimen komparatif, matriks konfusi TB/U, laporan klasifikasi per kelas, serta grafik batang *Permutation Feature Importance*.
4. ***Tab* Panduan Klinis & Formula Antropometri:** Memuat rumus baku $Z\text{-score}$ WHO/Permenkes No. 2 Tahun 2020 dan penjelasan metodologis.

### 4.5.2 Hasil Pengujian Fungsional (*Black-Box Testing*) dan Batasan Prototipe
Pengujian fungsional *black-box* dilakukan pada aplikasi web lokal yang berjalan di peladen `http://localhost:8501` dengan hasil sebagaimana dirangkum pada Tabel 4.12.

**Tabel 4.12 Hasil Pengujian Fungsional (*Black-Box Testing*) Prototipe SI-STUNTING**

| Kode Uji | Skenario Pengujian | Masukan Sistem | Keluaran yang Diharapkan | Status |
| :---: | :--- | :--- | :--- | :---: |
| **BB-01** | Pemuatan antarmuka & artefak model | Akses `http://localhost:8501` | Halaman utama SI-STUNTING dan keempat *tab* termuat tanpa galat | **Valid** |
| **BB-02** | Inferensi Mode 1 (3 Indeks Lengkap) | Data sampel default (`Ananda Rizky`, 24 bln, BBL 2,4 kg, BB 9,2 kg, TB 77,5 cm) | Menampilkan prediksi serentak: TB/U (*Stunted* 70,6%), BB/TB (*Gizi Baik* 95,1%), BB/U (*BB Kurang* 85,7%) | **Valid** |
| **BB-03** | Inferensi Mode 2 (Uji Ablasi 4 Fitur) | Pemilihan radio Mode 2 + 4 fitur riwayat lahir | Menonaktifkan input BB/TB terkini dan menampilkan proyeksi risiko stunting beserta probabilitasnya | **Valid** |
| **BB-04** | Tampilan evaluasi & grafik Bab 4 | Klik *tab* Evaluasi Model & *Feature Importance* | Menampilkan tabel 18 eksperimen, matriks konfusi 3x3, dan grafik batang *Permutation Importance* | **Valid** |

Meskipun pengujian *black-box* fungsional berjalan valid, batasan operasional tetap ditegaskan: aplikasi SI-STUNTING berstatus sebagai **prototipe akademik pembuktian konsep (*Proof of Concept*)** yang dilatih pada data simulasi dan belum melalui uji klinis (*clinical trial*), sehingga seluruh luaran dan rekomendasi tindak lanjut bersifat indikatif dan tidak boleh menggantikan diagnosis resmi tenaga medis.

---

## 4.6 Pembahasan Komprehensif dan Keterbatasan Penelitian

### 4.6.1 Keterkaitan dengan Penelitian Terdahulu
Temuan dalam penelitian ini memperluas diskursus literatur klasifikasi status gizi balita:
1. **Penanganan Ketidakseimbangan Data:** Sebagian besar studi terdahulu pada data stunting (seperti dirangkum oleh Alkhawaldeh, 2023) menggunakan SMOTE standar yang mengabaikan tipe data kategorik atau menerapkan SMOTE sebelum partisi validasi silang sehingga rentan kebocoran data. Penerapan SMOTE-NC di dalam pipeline validasi silang pada penelitian ini membuktikan bahwa penyeimbangan data sintetis mampu meningkatkan sensitivitas deteksi kelas minoritas pada model penguat gradien (XGBoost) dan Stacking Ensemble. Namun, temuan ini juga sejalan dengan Udu et al. (2025) dan Ayele et al. (2025) yang menemukan bahwa teknik oversampling berbasis tetangga terdekat dapat memicu distorsi perbatasan kelas (*decision boundary distortion*) pada model pohon acak (Random Forest) ketika ketimpangan data sangat curam.
2. **Integrasi Stacking Ensemble:** Pemanfaatan Stacking Ensemble (RF + XGBoost dengan meta-learner Logistic Regression) menghasilkan kinerja yang stabil di seluruh partisi validasi silang. Meskipun tidak mengungguli XGBoost secara statistik pada data uji berukuran 200 sampel, arsitektur Stacking memberikan keunggulan berupa diversifikasi fungsi objektif klasifikasi melalui penggabungan model berbasis reduksi variansi (*bagging*) dan reduksi bias (*boosting*).

### 4.6.2 Keterbatasan Metodologis Penelitian
Sebagaimana telah dirumuskan pada Bab 3.7, penelitian ini memiliki tiga batasan metodologis utama yang harus dipertimbangkan dalam menarik kesimpulan:
1. **Keterbatasan Penggunaan Dataset Simulasi:** Data yang dianalisis merupakan data bangkitan komputasi berbasis formulasi klinis WHO dan Permenkes No. 2 Tahun 2020. Data ini tidak mengandung dinamika kesalahan manusiawi (*human error*), kalibrasi alat ukur posyandu yang tidak seragam, serta variasi demografis riil yang kerap ditemui pada data primer lapangan.
2. **Korelasi Deterministik Label (*Label Leakage / Target Overlap*):** Label status gizi balita pada hakikatnya dihitung langsung dari umur dan tinggi/berat badan saat ini. Keberadaan hubungan matematis langsung ini membuat model dengan mudah mencapai akurasi tinggi pada model penuh, yang sekaligus memperkuat urgensi dilakukannya eksperimen ablasi fitur riwayat kelahiran.
3. **Ukuran Sampel Uji dan Batasan Penarikan Kesimpulan:** Data uji independen terdiri dari 200 sampel, dengan jumlah sampel kelas minoritas yang relatif terbatas (17 sampel *Severely Stunted* dan 20 sampel *Stunted* pada target TB/U). Selisih performa antar-algoritma pada data uji berada pada rentang perbedaan 1 hingga 3 sampel klasifikasi. Oleh karena itu, kesimpulan performa model dalam penelitian ini diposisikan sebagai indikasi empiris, bukan bukti signifikansi inferensial mutlak populasi.
