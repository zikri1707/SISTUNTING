# Analisis Substansi Referensi Akademik, Research Gap, dan Pemetaan Landasan Skripsi (Bab 1–Bab 4)

**Topik Skripsi Acuan:**  
*Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC*  
**Program Studi:** Sistem Informasi, Fakultas Ilmu Komputer dan Teknologi Informasi (FIKTI), Universitas Gunadarma

---

## 1. Ringkasan Koleksi & Pengelompokan Referensi Terverifikasi

Seluruh **105 dokumen PDF lengkap (*full-text*)** terbitan tahun **2021–2026** (mayoritas 2024–2026) telah diunduh, diverifikasi keasliannya, diekstrak teksnya, dan dikelompokkan ke dalam 4 klaster di dalam folder `referensi_skripsi/`:

| No | Folder Klaster | Jumlah PDF | Fokus Utama |
| :--- | :--- | :---: | :--- |
| 1 | `01_Universitas_Gunadarma/` | 11 | Publikasi resmi E-Journal Universitas Gunadarma (*Jurnal Ilmiah Informatika Komputer*, *Tekno*, *UG Journal*), mencakup karya Prodi Sistem Informasi FIKTI tentang klasifikasi status gizi, SMOTE, Rule-Based AKG stunting, Gradient Boosting (XGBoost) + SHAP, Random Forest, serta implementasi aplikasi web/sistem informasi. |
| 2 | `02_Stacking_dan_Ensemble_Learning/` | 20 | Arsitektur *Stacking Ensemble*, *Voting*, *Bagging*, dan *Boosting* (RF, XGBoost, LightGBM, CatBoost, Logistic Regression meta-learner) pada kasus stunting dan malnutrisi anak, termasuk model *Explainable Stacking Ensemble*. |
| 3 | `03_Random_Forest_XGBoost_Stunting/` | 50 | Komparasi langsung Random Forest vs XGBoost, *hyperparameter tuning* (Optuna/GridSearchCV), integrasi SMOTE/ADASYN pada data Posyandu/Puskesmas/SKI/BKKBN, serta 1 dokumen **Skripsi penuh (89 halaman)** (*Yulisara, 2026*). |
| 4 | `04_Penanganan_Imbalance_SMOTE_SMOTENC/` | 24 | Penanganan *class imbalance* dengan **SMOTE-NC**, SMOTE, SMOTE+Tomek, SMOTE-ENN, pencegahan *data leakage* di dalam *cross-validation*, serta 1 dokumen **Skripsi penuh (64 halaman)** dari UIN Suska Riau (*Farhan, 2026*). |

### Statistik Kemunculan Metode & Teknologi di Korpus (105 PDF)
Hasil ekstraksi otomatis pada seluruh 105 PDF menunjukkan dominasi teknologi berikut:
- **Algoritma Utama:** Random Forest (91 dokumen), SVM (73), Decision Tree (64), XGBoost (62), Naive Bayes (55), Gradient Boosting (49), KNN (48), Logistic Regression (38).
- **Penanganan Imbalance:** SMOTE (70 dokumen), disertai varian khusus **SMOTE-NC**, ADASYN, SMOTE-ENN, dan SMOTE+Tomek.
- **Optimasi, Interpretabilitas & Deployment:** Streamlit / Web (54 dokumen), Optuna / GridSearchCV (38), SHAP / XAI / Permutation Feature Importance (29).

> **Catatan Akses Repository Gunadarma:** Portal katalog skripsi `library.gunadarma.ac.id/repository` memproteksi akses otomatis dengan proteksi Cloudflare/autentikasi, sedangkan `repository.gunadarma.ac.id` dan `publication.gunadarma.ac.id` tidak dapat dijangkau secara publik. Oleh karena itu, seluruh referensi Universitas Gunadarma diambil secara terverifikasi dari portal resmi **`ejournal.gunadarma.ac.id`** (*Jurnal Ilmiah Informatika Komputer*, Terakreditasi SINTA).

---

## 2. Analisis Substansi Mendalam (8 Aspek Kajian)

### A. Metode Penelitian yang Digunakan
1. **Kerangka Kerja (*Framework*):** Mayoritas penelitian di lingkungan FIKTI Universitas Gunadarma (Afdal et al., 2026; Dunia et al., 2026) serta studi *data mining* kesehatan menggunakan **CRISP-DM** (*Cross-Industry Standard Process for Data Mining*) atau alur eksperimen *machine learning* terstruktur (pengumpulan data → *preprocessing* → *splitting* → *resampling* → *modeling* → *hyperparameter tuning* → evaluasi → *deployment*).
2. **Desain Eksperimen:** Penelitian terbaru tahun 2025–2026 (Sugihartono et al., 2026; Resha & Toding, 2026; Istoningtyas et al., 2026; Suratno et al., 2026) menekankan **Stratified Train-Test Split (80:20)** yang dikombinasikan dengan **Stratified 5-Fold Cross-Validation** agar proporsi kelas minoritas (*stunted* dan *severely stunted*) tetap terjaga di setiap lipatan uji.

### B. Teknologi dan Algoritma yang Diterapkan
1. ***Base Learners* (Tree-Based Ensemble):**
   - **Random Forest (Bagging):** Terbukti stabil terhadap *noise* dan *outlier* serta tahan *overfitting* pada data tabular antropometri (Ramadhani et al., 2026; Rando et al., 2025; Arum et al., 2025).
   - **XGBoost (Gradient Boosting):** Unggul dalam menangkap pola non-linear dan mengoptimalkan kesalahan prediksi secara bertahap, sering meraih Recall dan AUC tertinggi (Dewandra et al., 2026; Hamid & Subhiyakto, 2025; Anhar & Soewito, 2025).
   - Pada studi Rando et al. (2025), algoritma *tree-based ensemble* (RF & XGBoost, akurasi 97,5%–99%) terbukti jauh mengungguli *deep learning* (ANN hanya 37% pada skenario multikelas dengan dataset lokal terbatas).
2. ***Stacking Ensemble & Meta-Learner*:**
   - Munawir et al. (2026) (*Stackstun*) dan Majid & Nawangsih (2026) menggunakan **Logistic Regression** sebagai *meta-learner* untuk menggabungkan keluaran probabilitas dari *base learners* (termasuk Random Forest), sehingga mampu menekan varians sekaligus bias model tunggal.
3. **Penanganan *Class Imbalance* (SMOTE vs SMOTE-NC):**
   - Dataset Posyandu dan Puskesmas selalu timpang (misalnya pada Nuriana & Yunita, 2026: 1.287 normal vs 43 stunting; Istoningtyas et al., 2026: rasio 12:1).
   - **SMOTE-NC** (*Synthetic Minority Over-sampling Technique for Nominal and Continuous*) digunakan secara khusus oleh Kirana (2026) dan Suratno et al. (2026) karena dataset status gizi balita mengandung fitur **campuran numerik** (usia, berat badan, tinggi badan, berat lahir) dan **kategorik/nominal** (jenis kelamin, status ASI eksklusif).
4. **Optimasi & Interpretabilitas:**
   - Penyetelan *hyperparameter* menggunakan `GridSearchCV` (Farhan, 2026) atau `Optuna` (Munawir et al., 2026; Sadewa & Kurniawan, 2026; Belferik et al., 2025; Kirana, 2026).
   - Interpretabilitas model menggunakan **Permutation Feature Importance** (Suratno et al., 2026) dan **SHAP** (Dunia et al., 2026; Resha & Toding, 2026).

### C. Alur Penelitian dan Tahapan Pengembangan Sistem
Alur terbaik yang ditemukan dari gabungan literatur (khususnya Resha & Toding, 2026; Istoningtyas et al., 2026; Suratno et al., 2026):
1. **Data Cleaning & Deduplikasi:** Penghapusan duplikasi, penanganan *missing values* (imputasi median di dalam pipeline latih), dan pengecekan *outlier* (IQR pada Adji et al., 2025).
2. **Kontrol *Data Leakage*:** Memastikan seluruh transformasi (*scaling* / *encoding* / *resampling* **SMOTE-NC**) **hanya di-fit pada data latih atau *training fold* di dalam pipeline CV**, bukan pada keseluruhan dataset sebelum split. Selain itu, variabel turunan langsung dari label (seperti nilai Z-score TB/U itu sendiri) tidak boleh dijadikan fitur input (Resha & Toding, 2026; Kirana, 2026).
3. **Deployment Sistem:** Aplikasi web interaktif berbasis **Streamlit** (Afdal et al., 2026) atau layanan web/microservices (Adji et al., 2025; Bahar et al., 2026) yang diuji dengan *black-box testing*.

### D. Teknik Pengumpulan dan Pengolahan Data
- **Sumber Data:** Data primer Posyandu/Puskesmas (Suratno et al., 2026; Nuriana & Yunita, 2026; Finda & Utomo, 2024), data Dinas Kesehatan Kabupaten/Kota (Farhan, 2026; Dewandra et al., 2026; Resha & Toding, 2026), dan Survei Kesehatan Indonesia / SKI (Mubarok et al., 2025).
- **Standar Pelabelan:** Baku antropometri **WHO 2006** dan **Permenkes RI No. 2 Tahun 2020** (Afdal et al., 2026; Dewandra et al., 2026), dengan pembagian multikelas (*severely stunted*, *stunted*, *normal*, *tall*).
- **Pengolahan Fitur:** *Label/One-Hot Encoding* untuk atribut kategorik, *MinMaxScaler* / *Z-Score normalization* untuk atribut numerik, dan pembagian fitur antropometri + riwayat kelahiran (berat lahir, panjang lahir).

### E. Hasil Penelitian dan Evaluasi Sistem
- **Bahaya *Accuracy Paradox*:** Penelitian Adji et al. (2025), Nuriana & Yunita (2026), serta Istoningtyas et al. (2026) membuktikan secara empiris bahwa tanpa *oversampling*, model dapat mencapai akurasi 91%–97% namun memiliki **Recall sangat rendah** pada kelas stunting (11,11% pada Nuriana & Yunita, 2026; 39,2% pada *severe stunting* di Istoningtyas et al., 2026).
- **Metrik Evaluasi Tepat:** Karena ketimpangan kelas dan risiko medis (*false negative* berarti balita stunting gagal mendapat intervensi), metrik utama yang direkomendasikan adalah **Macro Recall, Macro F1-Score, Balanced Accuracy, dan ROC-AUC** (Belferik et al., 2025; Suratno et al., 2026; Istoningtyas et al., 2026).
- **Prediktor Paling Berpengaruh:** Melalui analisis *Permutation Feature Importance* dan SHAP, tinggi badan terkini, berat badan, usia balita, dan berat lahir secara konsisten muncul sebagai prediktor utama (Suratno et al., 2026; Majid & Nawangsih, 2026; Nuriana & Yunita, 2026).

### F. Kelebihan dan Kekurangan Penelitian Sebelumnya

| Aspek | Kelebihan Penelitian Sebelumnya | Kekurangan / Keterbatasan yang Masih Ditemukan |
| :--- | :--- | :--- |
| **Algoritma** | Banyak studi membandingkan RF, XGBoost, LightGBM, SVM, dan KNN pada data balita Indonesia. | Sebagian besar masih membandingkan model secara terpisah (tunggal); sedikit yang menggabungkan **RF (bagging) + XGBoost (boosting)** dalam satu arsitektur **Stacking Ensemble** dengan meta-learner Logistic Regression. |
| **Penanganan Imbalance** | Penerapan SMOTE terbukti menaikkan Recall kelas minoritas secara signifikan. | Mayoritas masih memakai **SMOTE standar** (yang kurang tepat untuk fitur kategorik/nominal seperti jenis kelamin & ASI eksklusif), bukan **SMOTE-NC**. Beberapa studi juga masih melakukan SMOTE sebelum split sehingga rentan *data leakage*. |
| **Klasifikasi Kelas** | Ada studi yang sudah menguji 4 kelas (*severely stunted, stunted, normal, tall*). | Studi SMOTE-NC (Kirana, 2026; Suratno et al., 2026) belum menguji arsitektur Stacking (RF + XGBoost) dengan fitur riwayat kelahiran lengkap (berat lahir, panjang lahir, ASI eksklusif). |
| **Evaluasi** | Studi terbaru (2025–2026) mulai mengadopsi Macro F1 & Balanced Accuracy. | Masih ada penelitian yang melaporkan akurasi 100% atau hanya mengandalkan *accuracy* global tanpa menguji ketahanan terhadap *accuracy paradox*. |

---

## 3. *Research Gap* (Celah Penelitian yang Dijawab Skripsi Anda)

Berdasarkan sintesis 29 dokumen tersebut, terdapat **4 celah penelitian (*research gap*)** yang secara langsung dijawab oleh skripsi Anda:
1. **Belum adanya integrasi Stacking Ensemble (Random Forest + XGBoost dengan Meta-Learner Logistic Regression) dan SMOTE-NC** pada klasifikasi multikelas status gizi dan deteksi risiko stunting balita. Studi *Stacking* sebelumnya (Munawir et al., 2026; Majid & Nawangsih, 2026) masih memakai SMOTE standar atau tanpa *resampling*, sedangkan studi **SMOTE-NC** (Kirana, 2026; Suratno et al., 2026) baru menguji model tunggal (RF, DT, SVM, KNN).
2. **Pencegahan *Data Leakage* secara ketat dalam Pipeline Validasi Silang:** Banyak studi terdahulu belum mengenkapsulasi SMOTE-NC murni di dalam *training fold* pada *Stratified 5-Fold Cross-Validation*, atau masih memasukkan fitur turunan Z-score ke dalam prediktor.
3. **Keterpaduan Fitur Antropometri Terkini dan Riwayat Kelahiran:** Sebagian besar studi hanya memakai 4 fitur dasar (usia, jenis kelamin, BB, TB), sedangkan skripsi Anda memadukan parameter standar buku KIA & e-PPGBM (antropometri terkini + berat lahir, panjang lahir, dan status ASI eksklusif).
4. **Konteks Lokal Universitas Gunadarma (FIKTI Sistem Informasi):** Di lingkungan Universitas Gunadarma belum ditemukan penelitian yang menerapkan arsitektur *Stacking Ensemble (RF + XGBoost)* berbasis *SMOTE-NC* untuk deteksi dini stunting balita yang terintegrasi dengan aplikasi web skrining bagi kader Posyandu.

---

## 4. Pemetaan Acuan untuk Penyusunan Skripsi (Bab 1–Bab 4)

| Bab Skripsi | Referensi Kunci yang Dapat Dikutip | Kegunaan Spesifik |
| :--- | :--- | :--- |
| **Bab 1 (Pendahuluan)** | • Fatiha et al. (2026) [Gunadarma]<br>• Adji et al. (2025) [E-Journal Gunadarma]<br>• Nuriana & Yunita (2026)<br>• Prasetyo & Nugroho (2024)<br>• Istoningtyas et al. (2026) | • Data prevalensi stunting nasional SSGI 2024 (19,8%) & urgensi deteksi dini.<br>• Bukti empiris fenomena *accuracy paradox* pada data Posyandu/Puskesmas tanpa penyeimbangan kelas (akurasi tinggi, Recall stunting rendah).<br>• Perumusan *research gap* dan alasan penggunaan metrik Macro Recall & Macro F1. |
| **Bab 2 (Tinjauan Pustaka)** | • Afdal et al. (2026) [Gunadarma]<br>• Dunia et al. (2026) [Gunadarma]<br>• Munawir et al. (2026)<br>• Majid & Nawangsih (2026)<br>• Sugihartono et al. (2026)<br>• Kirana (2026) & Suratno et al. (2026)<br>• Rando et al. (2025) | • Landasan teori standar antropometri WHO 2006 & Permenkes RI No. 2 Tahun 2020.<br>• Landasan teori CRISP-DM, Random Forest (*bagging*), XGBoost (*boosting*), dan arsitektur *Stacking Ensemble* (Logistic Regression *meta-learner*).<br>• Konsep teoritis **SMOTE-NC** untuk data campuran numerik-kategorik.<br>• Kajian penelitian terdahulu (*State of the Art*) yang terstruktur. |
| **Bab 3 (Metodologi Penelitian)** | • Resha & Toding (2026)<br>• Suratno et al. (2026)<br>• Istoningtyas et al. (2026)<br>• Farhan (2026) [Skripsi UIN Suska]<br>• Afdal et al. (2026) [Gunadarma] | • Desain *leakage-aware pipeline*: Stratified 80:20 split + **SMOTE-NC** dienkapsulasi khusus di dalam *training fold* pada **Stratified 5-Fold Cross-Validation**.<br>• Penghapusan variabel Z-score dari input prediktor untuk mencegah kebocoran label.<br>• Teknik optimasi *hyperparameter* (`GridSearchCV`) dan perancangan aplikasi web skrining Posyandu. |
| **Bab 4 (Hasil dan Pembahasan)** | • Sugihartono et al. (2026)<br>• Hamid & Subhiyakto (2025)<br>• Belferik et al. (2025)<br>• Suratno et al. (2026)<br>• Majid & Nawangsih (2026)<br>• Nuriana & Yunita (2026) | • Kerangka komparasi hasil eksperimen *baseline* (tanpa SMOTE-NC) vs dengan SMOTE-NC pada model tunggal (RF, XGBoost) dan Stacking Ensemble.<br>• Pembahasan peningkatan **Macro Recall** dan **Macro F1-Score** pada kelas minoritas (*stunted* & *severely stunted*).<br>• Pembandingan temuan **Permutation Feature Importance** (tinggi badan terkini, berat lahir, usia balita) dengan hasil Suratno et al. (2026) dan Majid & Nawangsih (2026). |
