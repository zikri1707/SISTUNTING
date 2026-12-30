# BAB III
METODOLOGI PENELITIAN

## 3.1 Metode Penelitian (CRISP-DM)
Metodologi penelitian ini mengadopsi kerangka kerja **CRISP-DM (*Cross-Industry Standard Process for Data Mining*)** yang menyediakan alur kerja sistematis dan terstruktur untuk pengembangan model klasifikasi *machine learning* hingga tahap implementasi prototipe sistem. Pemilihan CRISP-DM didasarkan pada kesesuaiannya dengan karakteristik penelitian analitik data kesehatan yang menuntut keterlacakan dari perumusan masalah klinis hingga evaluasi statistik dan *deployment* aplikasi web interaktif.

Keenam tahapan CRISP-DM yang dijalankan dalam penelitian ini meliputi:
1. ***Business Understanding*** (Pemahaman Masalah dan Tujuan Penelitian)
2. ***Data Understanding*** (Pemahaman dan Eksplorasi Data Balita)
3. ***Data Preparation*** (Partisi Data, Prapemrosesan, dan Penyeimbangan SMOTE-NC di dalam *Pipeline*)
4. ***Modeling*** (Pelatihan *Random Forest*, *XGBoost*, *Stacking Ensemble*, dan Optimasi *Hyperparameter*)
5. ***Evaluation*** (Validasi Silang, Evaluasi Metrik Multikelas, Uji *McNemar*, *Permutation Feature Importance*, dan Uji Ablasi)
6. ***Deployment*** (Implementasi Prototipe Aplikasi Web *Streamlit* SI-STUNTING dan Pengujian *Black-Box*)

Alur keterkaitan keenam fase CRISP-DM pada penelitian ini disajikan pada Gambar 3.1.

![Alur Metodologi Penelitian Berbasis CRISP-DM](../gambar/crisp_dm_stunting.png)

## 3.2 Objek dan Data Penelitian

### 3.2.1 Objek dan Sumber Data
Objek penelitian ini adalah data antropometri dan riwayat kelahiran balita dalam rentang usia 0 hingga 59 bulan. Data yang digunakan merupakan **dataset simulasi representatif (*synthetic simulation dataset*) sebanyak 1.000 sampel balita** yang dibangkitkan secara terprogram menggunakan Python untuk mereplikasi parameter klinis Buku KIA dan sistem pencatatan e-PPGBM Kementerian Kesehatan RI.

Pembangkitan data dilakukan melalui simulasi distribusi normal terpotong (*clipped Gaussian distributions*) mengacu pada parameter kurva baku WHO Child Growth Standards (2006) dan Permenkes RI No. 2 Tahun 2020:
1. Usia dibangkitkan dalam rentang usia balita ($n = 1.000$; nilai empiris sampel berada pada rentang 1–59 bulan).
2. Pengukuran anak usia 0–23 bulan diperlakukan sebagai Panjang Badan Terlentang (*recumbent length*), sedangkan usia 24–59 bulan diperlakukan sebagai Tinggi Badan Berdiri (*stature*).
3. Nilai ideal pertumbuhan linear dan massa tubuh dihitung mengacu pada kurva baku WHO: $\text{TB}_{\text{ideal}} = 49{,}0 + (\text{umur}^{0{,}82}) \times 2{,}3$ dan $\text{BB}_{\text{ideal}} = 3{,}3 + (\text{umur}^{0{,}85}) \times 0{,}45$.
4. Sebanyak 22% sampel dialokasikan memiliki peluang risiko defisit pertumbuhan perinatal (BBLR $< 2{,}5\text{ kg}$ dan penghentian ASI eksklusif) sebagai parameter simulasi. Proporsi parameter risiko simulasi ini (22%) berbeda dengan proporsi balita *stunted* yang dihasilkan (18,5%), karena penetapan label status *stunting* dilakukan secara deterministik menggunakan formula $Z\text{-score}$ WHO pada tinggi badan hasil simulasi, bukan langsung dari alokasi risiko.

### 3.2.2 Atribut Dataset dan Distribusi Kelas Target
Pengenal unik `id_balita` dicatat hanya untuk pelacakan administratif dan dikeluarkan dari matriks fitur komputasi. Rincian tujuh variabel prediktor masukan ($X$) dan tiga target klasifikasi ($y$) disajikan pada Tabel 3.1.

**Tabel 3.1 Spesifikasi Atribut Dataset Penelitian**

| Peran | Nama Variabel | Tipe Data | Skala / Rentang | Keterangan Klinis |
| :--- | :--- | :--- | :--- | :--- |
| *Metadata* | `id_balita` | Teks | String unik | Dikeluarkan dari matriks fitur |
| **Fitur $X_1$** | `jenis_kelamin` | Kategorik Biner | 0: Laki-laki, 1: Perempuan | Variabel demografi biologis |
| **Fitur $X_2$** | `umur_bulan` | Numerik | 1 – 59 bulan | Umur kronologis balita |
| **Fitur $X_3$** | `berat_lahir_kg` | Numerik | 1,60 – 4,30 kg | Riwayat Berat Badan Lahir (BBL) |
| **Fitur $X_4$** | `panjang_lahir_cm` | Numerik | 40,0 – 54,0 cm | Riwayat Panjang Badan Lahir (PBL) |
| **Fitur $X_5$** | `asi_eksklusif` | Kategorik Biner | 0: Tidak, 1: Ya | Riwayat ASI eksklusif 0–6 bulan |
| **Fitur $X_6$** | `berat_badan_kg` | Numerik | 2,50 – 25,00 kg | Berat badan hasil ukur saat ini |
| **Fitur $X_7$** | `tinggi_badan_cm` | Numerik | 45,0 – 118,0 cm | Panjang/Tinggi hasil ukur saat ini |
| **Target $y_1$** | `status_stunting_tbu` | Target 1 (TB/U) | 3 Kategori Operasional | Normal, *Stunted*, *Severely Stunted* |
| **Target $y_2$** | `status_gizi_bbtb` | Target 2 (BB/TB) | 4 Kategori Operasional | Gizi Baik, Gizi Kurang, Gizi Buruk, Berisiko Gizi Lebih |
| **Target $y_3$** | `status_berat_bbu` | Target 3 (BB/U) | 4 Kategori Operasional | BB Normal, BB Kurang, BB Sangat Kurang, Risiko Lebih |

Distribusi frekuensi kelas empiris pada 1.000 sampel menunjukkan ketimpangan nyata di seluruh indeks target:
* **Target 1 (TB/U):** *Normal* 815 sampel (81,5%), *Stunted* 99 sampel (9,9%), dan *Severely Stunted* 86 sampel (8,6%). Kelas *Tinggi* berjumlah 0 sampel sehingga pemodelan beroperasi pada 3 kelas. Rasio kelas *Normal* terhadap total gabungan kelas minoritas *stunting* (185 sampel) adalah **4,4 : 1**.
* **Target 2 (BB/TB):** *Gizi Baik* 789 sampel (78,9%), *Gizi Kurang* 135 sampel (13,5%), *Berisiko Gizi Lebih* 51 sampel (5,1%), *Gizi Buruk* 23 sampel (2,3%), dan *Gizi Lebih* 2 sampel (0,2%). Kelas sangat langka *Gizi Lebih* (2 sampel) digabungkan ke dalam *Berisiko Gizi Lebih* menjadi 53 sampel (5,3%) agar partisi *Stratified 5-Fold Cross-Validation* dapat berjalan valid tanpa lipatan kosong.
* **Target 3 (BB/U):** *Berat Badan Normal* 856 sampel (85,6%), *Berat Badan Kurang* 114 sampel (11,4%), *Risiko Berat Badan Lebih* 18 sampel (1,8%), dan *Berat Badan Sangat Kurang* 12 sampel (1,2%).

## 3.3 Spesifikasi Perangkat Keras dan Perangkat Lunak
Seluruh eksperimen pemodelan, pengujian statistik, serta pengembangan prototipe aplikasi web dijalankan menggunakan spesifikasi perangkat keras dan perangkat lunak yang dirinci pada Tabel 3.2 dan Tabel 3.3.

**Tabel 3.2 Spesifikasi Perangkat Keras Penelitian**

| Komponen | Spesifikasi | Fungsi |
| :--- | :--- | :--- |
| Komputer / Laptop | Prosesor Multi-Core x86_64 | Eksekusi pelatihan model, validasi silang, dan peladen web lokal |
| Memori (RAM) | 16 GB DDR4 | Menampung dataset, matriks oversampling SMOTE-NC, dan artefak model |
| Penyimpanan | SSD NVMe | Penyimpanan dataset CSV, skrip Python, dan berkas model `.joblib` |

**Tabel 3.3 Spesifikasi Perangkat Lunak Penelitian**

| Perangkat Lunak / Pustaka | Versi | Fungsi Utama |
| :--- | :--- | :--- |
| Sistem Operasi | Windows 11 (64-bit) | Lingkungan eksekusi utama |
| Python | 3.12.0 | Bahasa pemrograman utama eksperimen dan aplikasi |
| `scikit-learn` | 1.9.1 | Partisi data, *StandardScaler*, *Random Forest*, *StackingClassifier*, *GridSearchCV*, metrik evaluasi, dan *Permutation Importance* |
| `xgboost` | 3.4.1 | Implementasi algoritma *Extreme Gradient Boosting* (*XGBoost*) |
| `imbalanced-learn` | 0.14.2 | Implementasi *SMOTE-NC* dan enkapsulasi *pipeline* |
| `scipy` | 1.15.x | Komputasi uji signifikansi statistik *McNemar* |
| `streamlit` | 1.66.1 | Kerangka kerja antarmuka prototipe aplikasi web **SI-STUNTING** |

## 3.4 Tahapan Penelitian Berbasis CRISP-DM

### 3.4.1 *Business Understanding*
Tahap pertama mengidentifikasi kebutuhan operasional di Posyandu dan Puskesmas, yaitu perlunya alat bantu skrining otomatis yang mampu mengklasifikasikan status gizi balita secara objektif pada tiga indeks (TB/U, BB/TB, BB/U) sekaligus mengatasi masalah *accuracy paradox* pada data yang timpang. Pada tahap ini dirumuskan pula sasaran teknis berupa perbandingan model tunggal vs *Stacking Ensemble*, analisis kontribusi fitur, uji ablasi fitur Buku KIA, serta integrasi prototipe web.

### 3.4.2 *Data Understanding*
Tahap kedua melakukan eksplorasi struktur 1.000 sampel balita, pemeriksaan statistik deskriptif (rata-rata, standar deviasi, nilai minimum, kuartil, maksimum) pada lima fitur numerik, pemeriksaan distribusi frekuensi pada dua fitur kategorik, serta pemetaan rasio ketimpangan kelas pada masing-masing target TB/U, BB/TB, dan BB/U.

### 3.4.3 *Data Preparation*
Seluruh tahapan rekayasa data dirancang dengan kontrol ketat terhadap *data leakage*:
1. ***Stratified Train-Test Split* (80:20):** Untuk masing-masing target klasifikasi (TB/U, BB/TB, BB/U), data dipartisi secara terpisah dan berstrata menjadi **800 sampel data latih (80%)** dan **200 sampel data uji independen (20%)** dengan `random_state = 42`. Data uji diisolasi sejak awal dan tidak pernah disentuh selama proses pelatihan maupun penyeimbangan data.
2. **Penyandian Kategorik (*Label Encoding*) & Standardisasi (*StandardScaler*):** Atribut nominal biner (`jenis_kelamin` dan `asi_eksklusif`) dikodekan menjadi `0` dan `1`. Lima atribut numerik distandardisasi menggunakan *StandardScaler* ($z = \frac{x - \mu}{\sigma}$), di mana nilai $\mu$ dan $\sigma$ dihitung (*fit*) murni dari data latih. Standardisasi penting agar metrik jarak Euclidean pada k-NN tidak didominasi oleh fitur berskala besar seperti tinggi badan.
3. **Penyeimbangan Kelas dengan SMOTE-NC di dalam *Pipeline*:** Karena dataset memadukan fitur numerik dan kategorik nominal, penelitian ini menggunakan **SMOTE-NC** (*Synthetic Minority Over-sampling Technique for Nominal and Continuous*) dengan parameter `categorical_features = [0, 4]`, `sampling_strategy = 'auto'`, `random_state = 42`, dan $k_{\text{neighbors}} = \min(5, n_{\text{minoritas}} - 1)$. Penyeimbangan SMOTE-NC dijalankan hanya pada partisi latih (serta di dalam lipatan latih *cross-validation*), sehingga data validasi dan data uji tetap mempertahankan distribusi asli.

### 3.4.4 *Modeling*
Penelitian ini membangun tiga model klasifikasi yang dijalankan terpisah untuk masing-masing target (TB/U, BB/TB, BB/U) di bawah dua skenario (**Skenario A: Tanpa SMOTE** dan **Skenario B: Dengan SMOTE-NC**), menghasilkan total **18 eksperimen komparatif**:
1. ***Base Learner* 1 — *Random Forest Classifier* (*Bagging*):** Penyetelan *hyperparameter* menggunakan *GridSearchCV* (5-Fold CV, `scoring='f1_macro'`) dengan ruang pencarian `n_estimators`: [50, 100, 200], `max_depth`: [5, 8, 10, None], `min_samples_split`: [2, 5, 10], dan `criterion`: ['gini', 'entropy'].
2. ***Base Learner* 2 — *XGBoost Classifier* (*Boosting*):** Penyetelan *hyperparameter* menggunakan *GridSearchCV* (5-Fold CV, `scoring='f1_macro'`) dengan ruang pencarian `n_estimators`: [50, 100, 200], `learning_rate`: [0.01, 0.05, 0.08, 0.1], `max_depth`: [3, 5, 7], `subsample`: [0.8, 1.0], dan `eval_metric`: ['mlogloss'].
3. ***Stacking Ensemble* (*Meta-Learner Logistic Regression*):** Menggabungkan probabilitas prediksi *out-of-fold* dari *Random Forest* dan *XGBoost* menggunakan validasi silang internal *Stratified 5-Fold CV*, kemudian diagregasi oleh *meta-learner* *Logistic Regression* (`solver='lbfgs'`, `max_iter=500`, $C=1{,}0$, `random_state=42`).

### 3.4.5 *Evaluation*
Tahap evaluasi menguji model pada dua lapisan: stabilitas pelatihan melalui *Stratified 5-Fold Cross-Validation* pada data latih (dilaporkan sebagai $\text{Mean} \pm \text{SD}$), serta generalisasi akhir pada 200 sampel data uji independen:
1. **Metrik Klasifikasi Multikelas:** *Confusion Matrix*, *Accuracy*, *Macro Precision*, *Macro Recall*, *Macro F1-Score*, dan *Multi-class ROC-AUC (One-vs-Rest)*.
2. **Uji Signifikansi Statistik *McNemar*:** Membandingkan pasangan model (*Stacking* vs *XGBoost* dan *Stacking* vs *Random Forest*) pada data uji yang sama menggunakan koreksi kontinuitas Edwards dan uji eksak binomial ($\alpha = 0,05$) guna memastikan apakah selisih performa bermakna secara statistik.
3. ***Permutation Feature Importance*:** Dihitung langsung pada model *Stacking Ensemble* di data uji ($N = 200$) dengan 10 kali repetisi acak berdasarkan penurunan metrik *Macro F1-Score*, menghindari bias *Gini importance* terhadap fitur kontinu.
4. **Eksperimen Uji Ablasi Fitur (4 Fitur):** Model *Stacking Ensemble* dilatih ulang khusus menggunakan **4 fitur** (`umur_bulan`, `berat_lahir_kg`, `panjang_lahir_cm`, dan `asi_eksklusif`) tanpa menyertakan `jenis_kelamin`, `berat_badan_kg`, dan `tinggi_badan_cm` guna menguji daya prediksi riwayat perinatal secara terisolasi.

### 3.4.6 *Deployment*
Tahap implementasi mengintegrasikan artefak model *Stacking Ensemble* terlatih (TB/U, BB/TB, BB/U, dan model ablasi 4 fitur) beserta *scaler* dan *encoder* (`.joblib`) ke dalam prototipe aplikasi web interaktif **SI-STUNTING** menggunakan kerangka kerja **Streamlit**.

#### A. Perancangan *UML Use Case Diagram*
Interaksi antara pengguna sistem dan fungsionalitas aplikasi web SI-STUNTING dimodelkan menggunakan *UML Use Case Diagram* pada Gambar 3.2. Terdapat dua aktor utama, yaitu **Kader Posyandu / Tenaga Kesehatan** (yang mengoperasikan modul skrining harian dan membaca panduan klinis) serta **Peneliti / Dosen Penguji** (yang juga dapat mengeksplorasi dataset simulasi dan meninjau hasil evaluasi 18 eksperimen Bab 4).

![UML Use Case Diagram Sistem Informasi SI-STUNTING](../gambar/uml_usecase_sistunting.png)

#### B. Perancangan *Mockup* Antarmuka Aplikasi
Rancangan antarmuka prototipe **SI-STUNTING** disusun dengan tata letak dua panel (bilah samping informasi metodologis + panel utama empat *tab* navigasi) sebagaimana ditampilkan pada Gambar 3.3. Panel utama menyediakan pemilih **Mode 1 (Skrining Komprehensif 3 Indeks)** dan **Mode 2 (Skrining Dini Buku KIA / Uji Ablasi 4 Fitur)** beserta kartu hasil klasifikasi, bilah probabilitas kelas, dan rekomendasi tindak lanjut indikatif.

![Mockup Antarmuka Aplikasi Web SI-STUNTING](../gambar/mockup_antarmuka_sistunting.png)

#### C. Rancangan Pengujian Fungsional (*Black-Box Testing*)
Sebelum digunakan sebagai demonstrasi akademik, aplikasi diuji menggunakan metode *black-box testing* untuk memverifikasi kesesuaian masukan dan keluaran pada skenario: (1) pemuatan artefak model `.joblib`, (2) inferensi Mode 1 untuk tiga indeks sekaligus, (3) inferensi Mode 2 (uji ablasi 4 fitur), serta (4) tampilan tabel evaluasi dan grafik *Permutation Feature Importance*.

## 3.5 Keterbatasan Metodologis Penelitian
Penelitian ini menetapkan tiga batasan metodologis utama:
1. **Keterbatasan Penggunaan Data Simulasi:** Dataset dibangun secara terprogram mengacu pada kurva WHO 2006 dan Permenkes No. 2 Tahun 2020, sehingga belum merefleksikan variasi galat alat ukur lapangan atau rekam medis primer pasien rumah sakit/posyandu.
2. **Korelasi Deterministik Label terhadap Fitur (*Label Leakage / Target Overlap*):** Label status gizi diturunkan secara matematis dari umur, jenis kelamin, dan berat/tinggi badan terkini, yang mendorong tingginya akurasi pada model penuh. Eksperimen ablasi 4 fitur ditambahkan khusus untuk mengisolasi pengaruh riwayat perinatal dari ketergantungan rumus tersebut.
3. **Ukuran Sampel Uji dan Penggabungan Kelas Langka:** Partisi data uji berjumlah 200 sampel dengan jumlah kasus minoritas terbatas (misalnya 17 *Severely Stunted* dan 20 *Stunted* pada TB/U), serta diperlukannya penggabungan kelas *Gizi Lebih* (2 sampel) pada target BB/TB agar *Stratified 5-Fold CV* berjalan valid.
