# UNIVERSITAS GUNADARMA
## FAKULTAS ILMU KOMPUTER & TEKNOLOGI INFORMASI

<br>

# KLASIFIKASI STATUS GIZI DAN DETEKSI RISIKO STUNTING PADA BALITA MENGGUNAKAN STACKING ENSEMBLE (RANDOM FOREST DAN XGBOOST) DENGAN PENANGANAN SMOTE-NC

### SKRIPSI
Diajukan Guna Melengkapi Sebagian Syarat Mencapai Gelar Sarjana Strata Satu (S1)

**Disusun Oleh :**
- Nama : Zikri Zildan
- NPM : 10121001
- Jurusan : Sistem Informasi
- Pembimbing : Dr. Kemal Ade Sekarwati, SKom., MMSI.

**JAKARTA**  
**2026**

---

# PERNYATAAN ORIGINALITAS DAN PUBLIKASI

Saya yang bertanda tangan di bawah ini,  
- Nama : Zikri Zildan  
- NPM : 10121001  
- Jurusan : Sistem Informasi  
- Fakultas : Ilmu Komputer dan Teknologi Informasi  
- Judul Skripsi : Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC  
- Tanggal Sidang : 15 November 2026  
- Tanggal Lulus : 15 November 2026  

Menyatakan bahwa tulisan ini merupakan hasil karya saya sendiri dan dapat dipublikasikan sepenuhnya oleh Universitas Gunadarma. Segala kutipan dalam bentuk apa pun telah mengikuti kaidah dan etika penulisan ilmiah yang berlaku. Mengenai isi dan tulisan merupakan tanggung jawab penulis, bukan Universitas Gunadarma.

Demi integritas dan pengembangan ilmu pengetahuan, saya menyetujui untuk memberikan Hak Bebas Royalti Non-Eksklusif (*Non-exclusive Royalty-Free Right*) kepada Universitas Gunadarma atas karya ilmiah saya ini beserta perangkat yang ada (jika diperlukan). Dengan Hak Bebas Royalti Non-Eksklusif ini, Universitas Gunadarma berhak menyimpan, mengalihmedia/formatkan, mengelola dalam bentuk pangkalan data (*database*), merawat, dan mempublikasikan skripsi saya selama tetap mencantumkan nama saya sebagai penulis/pencipta dan sebagai pemilik Hak Cipta.

Demikian pernyataan ini dibuat dengan sebenarnya dan dengan penuh kesadaran.

Depok, 15 November 2026

*[Meterai Rp10.000]*

**( Zikri Zildan )**

---

# LEMBAR PENGESAHAN

- **Judul Skripsi :** Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC
- **Nama :** Zikri Zildan
- **NPM :** 10121001
- **Jurusan :** Sistem Informasi
- **Fakultas :** Ilmu Komputer dan Teknologi Informasi

### KOMISI PEMBIMBING

| NO | NAMA | KEDUDUKAN | KETERANGAN |
| :-: | :--- | :--- | :--- |
| 1 | Dr. Kemal Ade Sekarwati, SKom., MMSI. | Ketua / Pembimbing | Paraf Terlampir |
| 2 | Dr. Lintang Yuniar Banowosari, SKom., MSc. | Anggota | |
| 3 | Dr. Pipit Dewi Arnesia, SKom., MMSI. | Anggota | |

*Tanggal Sidang : 15 November 2026*

### PANITIA UJIAN

| NO | NAMA | KEDUDUKAN |
| :-: | :--- | :--- |
| 1 | Prof. Dr. E. S. Margianti, SE., MM. | Ketua |
| 2 | Prof. Dr. Rer. Nat. Achmad Benny Mutiara, SSi., SKom. | Sekretaris |
| 3 | Dr. Kemal Ade Sekarwati, SKom., MMSI. | Anggota |
| 4 | Dr. Lintang Yuniar Banowosari, SKom., MSc. | Anggota |
| 5 | Dr. Pipit Dewi Arnesia, SKom., MMSI. | Anggota |

*Tanggal Lulus : 15 November 2026*

**Menyetujui:**  
Pembimbing Skripsi  
*(Dr. Kemal Ade Sekarwati, SKom., MMSI.)*  

**Mengetahui:**  
Kepala Bidang Sidang Ujian Skripsi  
*(Dr. Edi Sukirman, SSi., MM.)*  
*[Stempel Resmi Universitas Gunadarma]*

---

# ABSTRAK

**Zikri Zildan. 10121001**  
**KLASIFIKASI STATUS GIZI DAN DETEKSI RISIKO STUNTING PADA BALITA MENGGUNAKAN STACKING ENSEMBLE (RANDOM FOREST DAN XGBOOST) DENGAN PENANGANAN SMOTE-NC**  
Skripsi. Jurusan Sistem Informasi, Fakultas Ilmu Komputer dan Teknologi Informasi, Universitas Gunadarma, 2026.  
Kata Kunci : Antropometri, Golden Age, Random Forest, SMOTE-NC, Stacking Ensemble, Stunting, XGBoost.  
*(xiv + 85 + Lampiran)*

Status kesehatan dan kecukupan gizi pada anak usia dini merupakan faktor krusial yang menentukan mutu sumber daya manusia di masa depan, di mana rentang usia 0-59 bulan merupakan periode golden age bagi pertumbuhan otak dan fisik balita. Masalah stunting yang dinilai berdasarkan indikator Tinggi atau Panjang Badan menurut Umur (TB/U) masih menjadi tantangan kesehatan utama di Indonesia. Meskipun pemantauan antropometri dilaksanakan secara berkala di Posyandu dan Puskesmas, pengolahan data masih menghadapi hambatan berupa kerumitan penyesuaian tabel baku Z-score serta ketimpangan distribusi kelas data (class imbalance) di mana kasus stunting berstatus minoritas. Penelitian ini bertujuan membangun model komputasi cerdas klasifikasi multikelas status gizi dan deteksi risiko stunting balita dengan memadukan algoritma tree-based ensemble learning melalui arsitektur Stacking Ensemble yang diperkuat teknik Synthetic Minority Over-sampling Technique for Nominal and Continuous (SMOTE-NC). Dataset yang dianalisis mencakup 1.000 sampel balita usia 0 hingga 59 bulan yang merepresentasikan parameter buku KIA dan sistem pencatatan e-PPGBM sesuai standar Permenkes RI No. 2 Tahun 2020 dan baku WHO 2006, memuat atribut antropometri terkini serta riwayat kelahiran (berat lahir, panjang lahir, dan status ASI eksklusif). Data dipartisi secara berstrata (Stratified Split 80:20) di mana SMOTE-NC dienkapsulasi murni di dalam pipeline validasi silang pada data latih guna mencegah kebocoran informasi (data leakage). Model pembelajar dasar (Base Learners) terdiri atas Random Forest Classifier (bagging) dan XGBoost Classifier (boosting), sedangkan Logistic Regression bertindak sebagai Meta-Learner tingkat kedua. Penyetelan hyperparameter dilakukan via GridSearchCV pada validasi silang 5-fold (Stratified 5-Fold Cross-Validation). Hasil eksperimen menunjukkan bahwa integrasi SMOTE-NC di dalam arsitektur Stacking Ensemble berhasil memitigasi akurasi semu (accuracy paradox), menghasilkan peningkatan Macro Recall dan Macro F1-Score yang signifikan pada kategori minoritas stunting (stunted dan severely stunted) dibandingkan baseline tanpa SMOTE. Analisis Permutation Feature Importance membuktikan bahwa tinggi badan terkini, berat lahir, dan usia balita merupakan variabel prediktor dengan daya kontribusi terbesar. Sistem ini terbukti andal sebagai alat bantu pendukung keputusan bagi kader Posyandu untuk skrining awal stunting balita secara objektif, cepat, dan presisi.

*Daftar Pustaka (2001 - 2026)*

---

# ABSTRACT

**Zikri Zildan. 10121001**  
**NUTRITIONAL STATUS CLASSIFICATION AND EARLY STUNTING RISK DETECTION IN UNDER-FIVE CHILDREN USING STACKING ENSEMBLE (RANDOM FOREST AND XGBOOST) WITH SMOTE-NC HANDLING**  
Undergraduate Thesis. Department of Information Systems, Faculty of Computer Science and Information Technology, Universitas Gunadarma, 2026.  
Keywords : Child Anthropometry, Golden Age, Random Forest, SMOTE-NC, Stacking Ensemble, Stunting, XGBoost.  
*(xiv + 85 + Appendices)*

Early childhood nutritional status and healthcare adequacy are critical determinants of future human resource quality, with the under-five period (0-59 months) representing the golden age for cognitive and physical growth. Malnutrition, specifically stunting assessed via Height/Length-for-Age (H/A) indicators, remains a prominent public health challenge in Indonesia. Although regular anthropometric monitoring is conducted across Posyandu and Puskesmas facilities, data processing faces bottlenecks including Z-score lookup complexity and acute class distribution imbalance where stunted instances form a distinct minority. This research develops an intelligent computational multi-class classification model for nutritional status and early stunting risk detection by combining tree-based ensemble learning algorithms within a Stacking Ensemble architecture bolstered by the Synthetic Minority Over-sampling Technique for Nominal and Continuous (SMOTE-NC). The dataset encompasses 1,000 under-five children records (aged 0-59 months) replicating biological growth parameters from maternal-child health (KIA) handbooks and e-PPGBM registries under Ministry of Health Regulation No. 2/2020 and WHO 2006 standards, incorporating current anthropometry and perinatal birth history (birth weight, birth length, and exclusive breastfeeding status). A Stratified 80:20 Train-Test Split was enforced, with SMOTE-NC encapsulated strictly inside the training cross-validation pipeline to eliminate data leakage. The primary base learners comprise Random Forest Classifier (bagging) and XGBoost Classifier (boosting), aggregated by a second-level Logistic Regression meta-learner. Hyperparameter tuning was conducted via GridSearchCV over Stratified 5-Fold Cross-Validation. Empirical results demonstrate that integrating SMOTE-NC within the Stacking Ensemble framework successfully resolves the accuracy paradox, achieving substantial enhancements in Macro Recall and Macro F1-Score across minority stunting categories (stunted and severely stunted) compared to unhandled baselines. Permutation Feature Importance confirms that current height, birth weight, and chronological age provide the highest predictive contribution. The system proves robust as an objective, rapid decision-support instrument for community healthcare workers in precision stunting screening.

*Bibliography (2001 - 2026)*

---

# KATA PENGANTAR

Puji dan syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa atas limpahan rahmat, taufik, dan hidayah-Nya, sehingga penulis dapat menyelesaikan penulisan skripsi ini dengan judul "Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan Stacking Ensemble (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC" tepat pada waktunya.

Penulisan skripsi ini disusun guna melengkapi salah satu syarat kelulusan dalam mencapai gelar Sarjana Komputer (S.Kom.) pada Jurusan Sistem Informasi, Fakultas Ilmu Komputer dan Teknologi Informasi, Universitas Gunadarma.

Dalam proses penyusunan skripsi ini, penulis menyadari sepenuhnya bahwa kelancaran dan keberhasilan penelitian ini tidak terlepas dari bimbingan, dorongan, masukan, dan bantuan tulus dari berbagai pihak. Oleh karena itu, dengan kerendahan hati penulis menyampaikan ucapan terima kasih dan penghargaan setinggi-tingginya kepada:

1. **Prof. Dr. E. S. Margianti, SE., MM.**, selaku Rektor Universitas Gunadarma.
2. **Prof. Dr. Rer. Nat. Achmad Benny Mutiara, SSi., SKom.**, selaku Dekan Fakultas Ilmu Komputer dan Teknologi Informasi Universitas Gunadarma.
3. **Dr. Setia Wirawan, SKom., MMSI.**, selaku Ketua Jurusan Sistem Informasi Universitas Gunadarma.
4. **Dr. Edi Sukirman, SSi., MM.**, selaku Kepala Bagian Sidang Ujian Skripsi Universitas Gunadarma.
5. **Dr. Kemal Ade Sekarwati, SKom., MMSI.**, selaku Dosen Pembimbing Skripsi yang telah melimpahkan bimbingan keilmuan, ketelitian, kesabaran, serta arahan metodologis yang sangat berharga selama penyusunan naskah ini.
6. Bapak dan Ibu Dosen serta Staf Sekretariat Jurusan Sistem Informasi Universitas Gunadarma yang telah memberikan bekal ilmu pengetahuan yang berharga selama masa perkuliahan.
7. Rekan-rekan mahasiswa seperjuangan Jurusan Sistem Informasi angkatan 2022, atas kerja sama, semangat, diskusi ilmiah, serta kebersamaan selama masa studi.
8. Orang tua, ayahanda dan ibunda tercinta, serta segenap keluarga besar, yang tiada henti memanjatkan doa tulus, memberikan cinta kasih, pengorbanan, dan dukungan moril maupun materiil yang tak terhingga.

Penulis menyadari bahwa tulisan ini masih memiliki keterbatasan. Oleh sebab itu, kritik dan saran yang konstruktif dari pembaca sangat diharapkan demi penyempurnaan karya ilmiah ini. Akhir kata, semoga skripsi ini dapat memberikan manfaat nyata bagi pengembangan ilmu pengetahuan dan aplikasi kesehatan masyarakat.

Depok, 15 November 2026  
Penulis,  

**( Zikri Zildan )**

---

# DAFTAR ISI

- **HALAMAN JUDUL** ........................................................... i
- **LEMBAR PERNYATAAN ORIGINALITAS DAN PUBLIKASI** ........................... ii
- **LEMBAR PENGESAHAN** ...................................................... iii
- **ABSTRAK** ................................................................ iv
- **ABSTRACT** ............................................................... v
- **KATA PENGANTAR** ......................................................... vi
- **DAFTAR ISI** ............................................................. viii
- **DAFTAR TABEL** ........................................................... x
- **DAFTAR GAMBAR** .......................................................... xi
- **DAFTAR LAMPIRAN** ........................................................ xii
<br>

- **1. PENDAHULUAN** ......................................................... 1
  - 1.1 Latar Belakang .................................................. 1
  - 1.2 Rumusan Masalah ................................................. 4
  - 1.3 Batasan Masalah ................................................. 5
  - 1.4 Tujuan Penelitian ............................................... 6
  - 1.5 Metode Penelitian ............................................... 7
  - 1.6 Sistematika Penulisan ........................................... 8
<br>

- **2. TINJAUAN PUSTAKA** .................................................... 10
  - 2.1 Konsep Gizi Balita dan Periode Golden Age ....................... 10
  - 2.2 Standar Antropometri Anak dan Klasifikasi Status Gizi ........... 12
  - 2.3 Penanganan Ketidakseimbangan Kelas Data dengan SMOTE-NC ......... 16
  - 2.4 Konsep Ensemble Learning ........................................ 19
    - 2.4.1 Random Forest (Bagging) ................................... 20
    - 2.4.2 Extreme Gradient Boosting / XGBoost (Boosting) ............ 22
    - 2.4.3 Arsitektur Stacking Ensemble Learning ..................... 25
  - 2.5 Validasi Silang, Evaluasi Metrik, dan Permutation Feature Importance 28
  - 2.6 Telaah Penelitian Terdahulu ..................................... 32
<br>

- **3. METODE PENELITIAN** ................................................... 36
  - 3.1 Kerangka Kerja Penelitian ....................................... 36
  - 3.2 Sumber, Karakteristik, dan Keterbatasan Asal Data ............... 39
  - 3.3 Pembagian Partisi Data (Stratified Data Splitting) .............. 43
  - 3.4 Prapemrosesan Data dan Penempatan SMOTE-NC di dalam Pipeline .... 45
  - 3.5 Perancangan Arsitektur Model dan Ruang Pencarian Hyperparameter . 49
  - 3.6 Skenario Pengujian, Evaluasi Metrik, dan Permutation Feature Importance 53
  - 3.7 Keterbatasan Metodologis Penelitian ............................. 57
<br>

- **DAFTAR PUSTAKA** ......................................................... 59
- **LAMPIRAN** ............................................................... L-1

---

# DAFTAR TABEL

- **Tabel 3.1.** Variabel Prediktor Masukan dan Target Klasifikasi ........... 41
- **Tabel 3.2.** Distribusi Frekuensi Sampel Kelas Target Sebelum Partisi .... 42
- **Tabel 3.3.** Ruang Pencarian Hyperparameter GridSearchCV ................. 51

---

# DAFTAR GAMBAR

- **Gambar 3.1.** Diagram Alir Kerangka Kerja Penelitian Skripsi ............. 38

---

# DAFTAR LAMPIRAN

- **Lampiran 1.** Source Code Pipeline Machine Learning & Stacking Ensemble .. L-1
- **Lampiran 2.** Sampel Dataset 1.000 Balita ................................. L-6
- **Lampiran 3.** Hasil Pengujian Hyperparameter dan Confusion Matrix Model ... L-10

---



1. PENDAHULUAN

1.1 Latar Belakang

Status kesehatan dan kecukupan gizi pada anak usia dini merupakan faktor penting yang menentukan mutu sumber daya manusia di masa depan. Pada rentang usia 0-5 tahun, anak melewati fase pertumbuhan fisik dan perkembangan otak yang sangat pesat. Fase ini dikenal sebagai *golden age*, yaitu masa krusial dalam pembentukan kemampuan fisik, intelektual, dan perkembangan anak secara keseluruhan [4]. Jika asupan gizi pada masa ini tidak tercukupi, akibatnya dapat terbawa hingga dewasa, antara lain berupa kesulitan belajar, kerentanan yang lebih tinggi terhadap infeksi, terganggunya perkembangan kognitif, dan berkurangnya produktivitas kelak [5].

Stunting masih menjadi salah satu masalah gizi utama di Indonesia. Kondisi ini ditandai dengan panjang atau tinggi badan anak yang berada di bawah standar pertumbuhan sesuai usianya. Stunting pada umumnya disebabkan oleh kekurangan gizi dalam jangka panjang dan infeksi yang berulang, terutama pada masa 1.000 Hari Pertama Kehidupan (HPK) [12]. Penilaiannya merujuk pada standar pertumbuhan anak dari *World Health Organization* atau WHO [24], dengan indikator Panjang Badan menurut Umur (PB/U) atau Tinggi Badan menurut Umur (TB/U). Anak dikategorikan pendek (*stunted*) jika Z-score berada pada rentang -3 hingga kurang dari -2 standar deviasi (SD), dan dikategorikan sangat pendek (*severely stunted*) jika Z-score kurang dari -3 SD [24]. Oleh sebab itu, pemantauan pertumbuhan anak secara rutin diperlukan untuk mengetahui status gizinya dan mendeteksi gangguan pertumbuhan sejak dini [14].

Pemantauan status gizi balita pada umumnya dilaksanakan melalui layanan kesehatan dasar, yakni Pos Pelayanan Terpadu (Posyandu) dan Pusat Kesehatan Masyarakat (Puskesmas). Dalam kegiatan ini, kader mengukur parameter antropometri berupa berat badan, panjang atau tinggi badan, dan umur anak. Hasil pengukuran tersebut kemudian dipakai untuk menilai perkembangan pertumbuhan balita melalui Kartu Menuju Sehat (KMS) atau aplikasi pencatatan kesehatan elektronik. Walaupun pemantauan dilakukan secara berkala, pengolahan dan penilaian data pertumbuhan masih menghadapi sejumlah hambatan yang dapat memengaruhi akurasi hasil dan kecepatan dalam mengenali gangguan gizi [20].

Hambatan pertama terletak pada penentuan status gizi, yang menuntut ketelitian dalam menyesuaikan hasil pengukuran dengan standar antropometri. Kader Posyandu harus menguasai tabel dan grafik pertumbuhan agar dapat menentukan kategori pertumbuhan anak berdasarkan umur dan jenis kelamin. Bila jumlah balita yang diperiksa banyak, proses ini dapat memakan waktu cukup lama. Di samping itu, kekeliruan dalam membaca tabel, mencatat data, atau menafsirkan hasil pengukuran dapat mengurangi ketepatan penilaian status gizi [9].

Hambatan kedua berkaitan dengan pengenalan dini terhadap perubahan pola pertumbuhan balita. Penilaian yang bertumpu pada satu indikator saja belum tentu menggambarkan kondisi pertumbuhan anak secara utuh. Agar evaluasi lebih menyeluruh, hubungan antara umur, jenis kelamin, berat badan, tinggi badan, riwayat kelahiran (berat dan panjang lahir), dan sanitasi lingkungan perlu dipertimbangkan secara simultan [21], [15]. Jika perubahan pola pertumbuhan tidak terdeteksi dengan baik, perlambatan pertumbuhan (*growth faltering*) berisiko diketahui terlambat [16]. Padahal, deteksi perubahan pertumbuhan yang lebih awal membantu tenaga kesehatan menentukan balita yang perlu mendapat pemeriksaan dan penanganan lanjutan [11].

Selain itu, data antropometri yang dikumpulkan secara rutin sebenarnya masih dapat dimanfaatkan lebih jauh untuk analisis status gizi. Selama ini data tersebut lebih banyak digunakan untuk pencatatan, pemantauan, dan pelaporan berkala. Dengan metode komputasi, data yang sama dapat diolah untuk menemukan pola keterkaitan antarkomponen pertumbuhan. Pemanfaatan teknologi ini memungkinkan klasifikasi status gizi dilakukan secara otomatis sehingga pengolahan data menjadi lebih sistematis, dan informasi yang dihasilkan dapat menjadi pertimbangan dalam pemantauan kesehatan balita [1].

Perkembangan kecerdasan buatan, khususnya *Machine Learning*, membuka peluang untuk membangun sistem yang dapat mempelajari pola dari data dan menggunakannya untuk klasifikasi [20]. Random Forest dan *Extreme Gradient Boosting* (XGBoost) adalah dua algoritma *tree-based ensemble learning* yang terbukti andal untuk data kesehatan berbentuk tabular. Random Forest menggunakan teknik *bootstrap aggregating* (*bagging*), yaitu menggabungkan banyak pohon keputusan secara paralel untuk menjaga kestabilan model dan menghindari *overfitting* [9]. Adapun XGBoost menerapkan *gradient boosting* secara berurutan, dengan setiap pohon baru dibangun untuk mengoreksi kesalahan residu pohon sebelumnya (Abdul Goffar, Eliviani dan Ayu Wulandhari 2025; Shen, Zhao dan Jiang 2023). Menggabungkan keduanya dalam arsitektur *Stacking Ensemble Learning* dengan teknik penyeimbangan kelas *Synthetic Minority Oversampling Technique* (SMOTE) memungkinkan model menangkap pola hubungan non-linear yang kompleks, mengatasi distribusi kelas stunting yang tidak seimbang (*imbalanced dataset*), serta menghasilkan tingkat kepentingan fitur (*feature importance*) untuk menunjukkan sumbangan tiap variabel terhadap hasil klasifikasi (Ayele et al. 2025; Mgomezulu et al. 2025; Bitew, Sparks dan Nyarko 2022).

Telaah terhadap penelitian-penelitian terdahulu menunjukkan adanya celah penelitian (*research gap*). Abdul Goffar et al. [1] dan Sinaga et al. [20] telah membandingkan Random Forest, *Gradient Boosting*, dan XGBoost untuk prediksi stunting, tetapi belum memadukannya secara mendalam dengan SMOTE maupun *Stacking Ensemble*. Gustriansyah et al. [9] menerapkan Random Forest untuk klasifikasi status gizi multikelas, namun sampelnya terbatas (200 data) dan tidak memuat atribut riwayat kelahiran (berat dan panjang lahir) maupun status ASI. Di sisi lain, Puspita dan Kartikasari [17] serta Hasdyna et al. [10] berfokus pada klasterisasi wilayah tingkat kecamatan atau kabupaten, sehingga belum menghasilkan deteksi risiko pada level individu balita. Sementara itu, Banjar et al. [3] dan Religia et al. [18] menunjukkan bahwa Random Forest tunggal tanpa dikombinasikan dengan algoritma *boosting* masih rentan terhadap *accuracy paradox*, yaitu akurasi keseluruhan terlihat tinggi tetapi *Recall* dan *F1-Score* pada kelas minoritas tetap rendah.

Berbeda dari penelitian sebelumnya yang umumnya memakai algoritma tunggal tanpa penanganan ketimpangan kelas atau hanya memetakan data agregat wilayah, skripsi ini mengombinasikan teknik penyeimbangan data SMOTE dengan *Stacking Ensemble Learning* yang menggabungkan Random Forest (*bagging*) dan XGBoost (*boosting*) sekaligus (Ayele et al. 2025; Mgomezulu et al. 2025; Bitew, Sparks dan Nyarko 2022). Kebaruan penelitian ini mencakup tiga aspek. Pertama, prapemrosesan SMOTE diintegrasikan dengan arsitektur *Stacking Ensemble* (Random Forest dan XGBoost) untuk mengatasi *accuracy paradox* dan meningkatkan sensitivitas (*Recall*) dalam deteksi dini kasus *stunted* dan *severely stunted* (Shen, Zhao dan Jiang 2023; Banjar et al. 2022). Kedua, variabel yang digunakan tidak hanya umur, berat badan, dan tinggi badan saat ini, tetapi juga riwayat kelahiran (berat badan lahir, panjang badan lahir, dan status ASI eksklusif) untuk memetakan klasifikasi status gizi sesuai standar antropometri WHO (Sinaga, Hayati dan Rahayu 2026; Ndagijimana et al. 2023). Ketiga, penelitian ini menyediakan analisis *feature importance* untuk mengidentifikasi faktor penentu utama risiko stunting pada tingkat individu balita (Hendy et al. 2025; Sinharoy et al. 2026).

Berdasarkan permasalahan dan celah penelitian tersebut, penelitian ini difokuskan pada pengembangan model klasifikasi status gizi dan deteksi dini risiko stunting pada balita dengan metode *Stacking Ensemble Learning* (Random Forest dan XGBoost) berbasis SMOTE. Sistem yang dihasilkan diharapkan dapat membantu kader Posyandu dan tenaga kesehatan mengolah data pertumbuhan balita secara lebih praktis, objektif, dan terstruktur. Sistem ini berperan sebagai alat bantu untuk mempercepat skrining awal dan memberikan informasi dini tentang kondisi pertumbuhan anak, bukan menggantikan pemeriksaan maupun diagnosis medis oleh tenaga kesehatan.

1.2 Rumusan Masalah

Berdasarkan latar belakang yang telah dipaparkan, rumusan masalah dalam penelitian ini adalah sebagai berikut.

1. Bagaimana tahapan prapemrosesan data antropometri balita, dan bagaimana mengatasi ketidakseimbangan distribusi kelas minoritas (*imbalanced dataset*) dengan teknik SMOTE yang dijalankan di dalam *pipeline* validasi silang?

2. Bagaimana menerapkan dan menggabungkan algoritma Random Forest dan XGBoost dalam arsitektur *Stacking Ensemble Learning* untuk mengklasifikasikan status gizi berdasarkan tiga indeks antropometri (TB/U, BB/TB, dan BB/U) serta mendeteksi dini risiko stunting pada balita?

3. Bagaimana perbandingan kinerja klasifikasi, setelah optimasi *hyperparameter*, antara model dengan dan tanpa SMOTE, serta antara Random Forest tunggal, XGBoost tunggal, dan *Stacking Ensemble*, dan sejauh mana kombinasi metode tersebut dapat mengurangi dampak *accuracy paradox*?

4. Variabel prediktor apa saja (antropometri dan riwayat kelahiran) yang memberikan kontribusi prediktif terbesar (*feature importance*) terhadap keputusan klasifikasi model?

1.3 Batasan Masalah

Ruang lingkup penelitian ini membatasi batasan operasional serta cakupan teknis yang menjadi fokus kajian agar pelaksanaan penelitian tetap terarah:

1. Objek Penelitian: Data balita dalam rentang usia 0 hingga 59 bulan (di bawah lima tahun).

2. Fitur Prediktor: Parameter masukan (*input features*) yang dianalisis mencakup 7 (tujuh) atribut determinan:

   * Atribut Antropometri: Jenis Kelamin, Usia balita (*age in months*), Berat Badan terkini (kg), dan Panjang/Tinggi Badan terkini (cm).

   * Atribut Riwayat Kelahiran dan Pola Asuh: Berat Badan Lahir (BBL dalam kg), Panjang Badan Lahir (PBL dalam cm), dan Status ASI Eksklusif (Ya/Tidak).

3. Standar Acuan Gizi: Kategori penentuan status gizi dan stunting mengacu secara resmi pada Standar Antropometri Anak dalam Peraturan Menteri Kesehatan Republik Indonesia Nomor 2 Tahun 2020 (Kementerian Kesehatan Republik Indonesia 2020\) yang mengadopsi *World Health Organization Child Growth Standards* [24].

4. Target Klasifikasi: Target penentuan status pertumbuhan balita diklasifikasikan secara rinci berdasarkan 3 (tiga) indeks antropometri standar:

   * Indeks TB/U (Deteksi Risiko Stunting): Sangat Pendek (*Severely Stunted*), Pendek (*Stunted*), Normal, dan Tinggi.

   * Indeks BB/TB (Status Gizi Akut / *Wasting*): Gizi Buruk, Gizi Kurang, Gizi Baik, Berisiko Gizi Lebih, Gizi Lebih, dan Obesitas.

   * Indeks BB/U (Status Berat Badan / *Underweight*): Berat Badan Sangat Kurang, Berat Badan Kurang, Berat Badan Normal, dan Risiko Berat Badan Lebih.

5. Metode dan Kombinasi Algoritma: Pemodelan klasifikasi dibangun dengan mengombinasikan teknik *Synthetic Minority Oversampling Technique* (SMOTE) dan metode *Stacking Ensemble Learning* yang mengintegrasikan algoritma Random Forest (*bagging*) dan *Extreme Gradient Boosting* / XGBoost (*boosting*) sebagai *base learners*, serta *Logistic Regression* sebagai *meta-learner*.

6. Metrik Evaluasi: Performa model diuji menggunakan *Stratified 5-Fold Cross-Validation* dan dievaluasi berdasarkan metrik *Confusion Matrix*, *Accuracy*, *Precision*, *Recall*, *F1-Score*, dan ROC-AUC.

1.4 Tujuan Penelitian

Tujuan yang ingin dicapai dalam penelitian ini adalah sebagai berikut:

1. Melaksanakan tahap prapemrosesan data (*data preprocessing*), yang meliputi pembersihan data, penanganan nilai hilang (*missing values*), pengubahan data kategorik menjadi numerik dengan *label encoding*, standardisasi fitur, serta penyeimbangan distribusi kelas minoritas pada setiap target klasifikasi dengan teknik SMOTE yang dijalankan di dalam *pipeline* validasi silang agar tidak terjadi kebocoran data (*data leakage*).

2. Menerapkan dan menggabungkan algoritma Random Forest dan XGBoost dalam arsitektur *Stacking Ensemble Learning* untuk membangun model klasifikasi multikelas yang dapat menentukan status gizi dan mendeteksi dini risiko stunting pada balita secara otomatis.

3. Melakukan eksperimen optimasi *hyperparameter*, lalu menganalisis dan membandingkan kinerja klasifikasi antara Random Forest tunggal, XGBoost tunggal, dan *Stacking Ensemble*, baik dengan maupun tanpa SMOTE, untuk melihat seberapa jauh penyeimbangan data dan kombinasi algoritma dapat meningkatkan kinerja evaluasi serta mengurangi dampak *accuracy paradox*.

4. Mengidentifikasi kontribusi relatif tiap variabel (*feature importance*) dalam proses klasifikasi, guna mengetahui variabel prediktor (antropometri dan riwayat kelahiran) yang memiliki bobot terbesar dalam keputusan prediksi model.

### 1.5 Metode Penelitian

Metode penelitian yang diterapkan dalam penyusunan skripsi ini dirancang secara sistematis dengan mengadopsi siklus pengembangan model machine learning terapan, yang mencakup lima tahapan utama:
1. Pengumpulan Data: Menggunakan dataset balita usia 0 hingga 59 bulan sebanyak 1.000 sampel yang merepresentasikan parameter buku KIA dan pencatatan e-PPGBM sesuai standar Permenkes No. 2 Tahun 2020 dan acuan pertumbuhan WHO 2006.
2. Prapemrosesan Data dan Penyeimbangan Kelas: Melakukan pembersihan data, penanganan nilai hilang dengan imputasi median data latih, standardisasi fitur numerik menggunakan StandardScaler, serta penyeimbangan distribusi kelas target minoritas menggunakan teknik SMOTE-NC yang dienkapsulasi ketat di dalam pipeline lipatan validasi silang guna mencegah kebocoran informasi (data leakage).
3. Pembagian Partisi Data: Menerapkan Stratified Train-Test Split dengan proporsi 80% data latih (800 sampel) untuk proses pembelajaran dan optimasi hyperparameter, serta 20% data uji (200 sampel) yang diisolasi ketat untuk evaluasi performa akhir.
4. Pelatihan Model Komparatif dan Stacking Ensemble: Membangun model klasifikasi berbasis pohon keputusan, yaitu Random Forest Classifier (bagging) dan XGBoost Classifier (boosting) sebagai model pembelajar dasar (base learners), serta menggabungkan keduanya ke dalam arsitektur Stacking Ensemble Learning dengan Meta-Learner Logistic Regression.
5. Optimasi Hyperparameter dan Evaluasi Kinerja: Melakukan penyetelan hyperparameter melalui GridSearchCV berbasis Stratified 5-Fold Cross-Validation, serta menguji generalisasi model pada data uji independen menggunakan metrik Confusion Matrix, Accuracy, Macro Precision, Macro Recall, Macro F1-Score, Multi-class ROC-AUC, dan analisis signifikansi Permutation Feature Importance.

### 1.6 Sistematika Penulisan

Sistematika penulisan laporan skripsi ini disusun dalam lima bab yang saling berkesinambungan, dengan uraian sebagai berikut.

Bab 1 Pendahuluan menjelaskan latar belakang masalah stunting dan status gizi balita, celah penelitian (*research gap*) dari studi terdahulu yang ditelaah melalui jurnal minimal terakreditasi SINTA 2 dan terindeks Scopus, serta urgensi penggunaan kombinasi SMOTE dan *Stacking Ensemble* (Random Forest dan XGBoost). Bab ini juga memuat rumusan masalah, ruang lingkup penelitian, tujuan penelitian, dan sistematika penulisan laporan.

Bab 2 Tinjauan Pustaka berisi landasan teori dan telaah literatur dari jurnal terakreditasi minimal SINTA 2 dan jurnal internasional bereputasi. Pembahasannya mencakup konsep gizi balita dan periode *golden age*, standar antropometri anak WHO dan Permenkes No. 2 Tahun 2020, penanganan data tidak seimbang (*imbalanced dataset*) dengan SMOTE, konsep *ensemble learning* (*bagging* pada Random Forest dan *boosting* pada XGBoost), arsitektur *Stacking Ensemble*, validasi dengan *Stratified K-Fold Cross-Validation*, serta metrik evaluasi klasifikasi (*Confusion Matrix*, *Accuracy*, *Precision*, *Recall*, *F1-Score*, dan ROC-AUC).

Bab 3 Metodologi Penelitian memaparkan langkah-langkah pelaksanaan penelitian secara sistematis, dimulai dari diagram alur kerja, pengumpulan dataset balita, prapemrosesan data (pembersihan, *encoding*, dan *scaling*), penerapan SMOTE pada data latih di dalam *pipeline* validasi silang, perancangan arsitektur *Stacking Ensemble* (Random Forest dan XGBoost), optimasi *hyperparameter*, hingga skenario pengujian komparatif model.

Bab 4 Hasil dan Pembahasan menguraikan implementasi algoritma dalam kode program dan analisis distribusi data antropometri. Bab ini juga mengevaluasi kinerja model sebelum dan sesudah penerapan SMOTE, membandingkan Random Forest, XGBoost, dan *Stacking Ensemble*, serta menginterpretasikan *confusion matrix* dan kurva ROC-AUC. Selain itu, dibahas analisis *feature importance* pada variabel prediktor balita beserta kelebihan dan keterbatasan model yang dihasilkan.

Bab 5 Kesimpulan dan Saran menyajikan kesimpulan keseluruhan yang menjawab rumusan masalah dan tujuan penelitian berdasarkan hasil pengujian empiris, disertai saran yang membangun bagi pengembangan penelitian berikutnya.

2. TINJAUAN PUSTAKA

### **2.1 Konsep Gizi Balita dan Periode Golden Age**

Kesehatan dan status gizi pada anak usia dini memegang peranan krusial dalam menentukan kualitas pertumbuhan biologis serta kapasitas intelektual manusia di masa mendatang. Rentang usia balita (0–59 bulan) diklasifikasikan sebagai periode *golden age*, yaitu jendela kritis di mana proses maturasi organogenesis, diferensiasi neuron otak, serta pertumbuhan linear fisik berlangsung dalam laju akselerasi tertinggi [4]. Gangguan pemenuhan mikronutrien dan makronutrien pada interval krusial 1.000 Hari Pertama Kehidupan (HPK) yang terhitung sejak fase konsepsi intrauterin hingga anak berusia dua tahun menimbulkan defisit metabolisme yang berpotensi menetap hingga dewasa. Kondisi malnutrisi kronis ini berkaitan dengan peningkatan kerentanan terhadap infeksi saluran napas dan pencernaan, perlambatan perkembangan kognitif, serta penurunan produktivitas kelak [5], [14].

Manifestasi awal dari kegagalan proses tumbuh kembang umumnya bermula dari fenomena perlambatan kurva pertumbuhan (*growth faltering*), yang sering kali tidak disadari sebelum balita jatuh ke dalam kondisi patologis. Penelitian menunjukkan bahwa timbulnya *growth faltering* pada bayi berkaitan dengan faktor riwayat perinatal seperti Berat Badan Lahir Rendah (BBLR \< 2.500 gram), panjang lahir rendah (\< 48 cm), serta penghentian ASI eksklusif sebelum usia enam bulan [11], [16]. Oleh karena itu, evaluasi pertumbuhan anak memerlukan pemantauan terhadap faktor riwayat kelahiran dan pola asuh awal secara terpadu di samping pengukuran antropometri rutin.

### **2.2 Standar Antropometri Anak dan Klasifikasi Status Gizi**

Antropometri gizi anak merupakan instrumen pengukuran dimensi kuantitatif non-invasif yang diadopsi secara luas untuk menilai status kecukupan nutrisi dan pola pertumbuhan skeletal anak. Organisasi Kesehatan Dunia (*World Health Organization* / WHO) menetapkan kurva *WHO Child Growth Standards* yang diturunkan melalui studi *Multicentre Growth Reference Study* (MGRS), mencakup sampel balita sehat dari enam negara representatif global [24]. Di Indonesia, acuan baku ini diadopsi secara resmi melalui Peraturan Menteri Kesehatan Republik Indonesia Nomor 2 Tahun 2020 tentang Standar Antropometri Anak [12].

Penilaian status gizi klinis dilakukan melalui transformasi parameter hasil ukur mentah mencakup umur (bulan), jenis kelamin, berat badan (kg), dan panjang/tinggi badan (cm) ke dalam nilai deviasi baku standar yang disebut Z-score. Mengacu pada ketentuan Permenkes RI No. 2 Tahun 2020, nilai deviasi standar (SD) yang digunakan bersifat asimetris, yaitu dihitung berdasarkan selisih antara median (M) dengan nilai rujukan pada persentil deviasi yang bersesuaian:

Z-score = (X - M) / SD

di mana X merepresentasikan nilai pengukuran riil balita, dan M adalah nilai median populasi rujukan standar pada kelompok umur dan jenis kelamin yang bersesuaian. Mengacu pada Permenkes RI No. 2 Tahun 2020, penilaian status pertumbuhan balita diklasifikasikan ke dalam tiga indeks utama:

1. **Indeks Tinggi Badan menurut Umur (TB/U) atau Panjang Badan menurut Umur (PB/U):**

   * *Sangat Pendek (Severely Stunted)*: Z-score<-3,0\ SD

   * *Pendek (Stunted)*: -3,0\ SD<=q Z-score<-2,0\ SD

   * *Normal*: -2,0\ SD<=q Z-score<=q +3,0\ SD

   * *Tinggi*: Z-score>+3,0\ SD

2. **Indeks Berat Badan menurut Tinggi Badan (BB/TB) atau Berat Badan menurut Panjang Badan (BB/PB):**

   * *Gizi Buruk (Severely Wasted)*: Z-score<-3,0\ SD

   * *Gizi Kurang (Wasted)*: -3,0\ SD<=q Z-score<-2,0\ SD

   * *Gizi Baik (Normal)*: -2,0\ SD<=q Z-score<=q +1,0\ SD

   * *Berisiko Gizi Lebih*: +1,0\ SD<Z-score<=q +2,0\ SD

   * *Gizi Lebih (Overweight)*: +2,0\ SD<Z-score<=q +3,0\ SD

   * *Obesitas (Obese)*: Z-score>+3,0\ SD

3. **Indeks Berat Badan menurut Umur (BB/U):**

   * *Berat Badan Sangat Kurang (Severely Underweight)*: Z-score<-3,0\ SD

   * *Berat Badan Kurang (Underweight)*: -3,0\ SD<=q Z-score<-2,0\ SD

   * *Berat Badan Normal*: -2,0\ SD<=q Z-score<=q +1,0\ SD

   * *Risiko Berat Badan Lebih*: Z-score>+1,0\ SD

### **2.3 Penanganan Ketidakseimbangan Kelas Data dengan SMOTE dan SMOTE-NC**

Salah satu tantangan umum dalam pemodelan klasifikasi data klinis adalah fenomena ketidakseimbangan distribusi kelas (*imbalanced class distribution*). Di lapangan, proporsi balita dengan status normal umumnya jauh lebih mendominasi dibandingkan kasus balita terindikasi *stunting*, gizi buruk, maupun gizi lebih [2]. Penggunaan algoritma klasifikasi standar pada kondisi data tidak seimbang rentan memicu *accuracy paradox*, yaitu situasi di mana model memperoleh akurasi keseluruhan yang tampak tinggi semata-mata karena memprediksi kelas mayoritas dengan tepat, sementara kemampuan mengenali sampel pada kelas minoritas (*Recall*) bernilai rendah [7].

Untuk membantu menyeimbangkan distribusi data latih, teknik *Synthetic Minority Oversampling Technique* (SMOTE) diperkenalkan oleh Chawla et al. [7]. Pada dataset campuran yang memuat fitur numerik kontinu serta fitur kategorik biner (seperti jenis kelamin dan status ASI eksklusif bernilai 0 atau 1), varian SMOTE-NC (*Synthetic Minority Oversampling Technique for Nominal and Continuous*) digunakan. Pada fitur numerik, interpolasi Euclidean digunakan untuk membangkitkan data sintetis, sedangkan pada fitur kategorik, nilai sintetis ditentukan berdasarkan modus (*most frequent category*) dari tetangga terdekat yang dievaluasi. Seluruh proses penyeimbangan kelas wajib dijalankan secara lokal di dalam lipatan data latih (*training fold*) pada skema validasi silang guna mencegah kebocoran data (*data leakage*) ke data validasi atau data uji (Chawla et al. 2002; Mgomezulu et al. 2025).

### **2.4 Konsep Ensemble Learning**

*Ensemble learning* adalah paradigma pemodelan prediktif komputasi di mana sejumlah model pembelajar dasar (*base learners*) digabungkan untuk menghasilkan keputusan klasifikasi dengan kapabilitas generalisasi yang lebih stabil dibandingkan penggunaan satu model tunggal. Dua pendekatan berbasis pohon keputusan yang banyak diterapkan adalah *bagging* dan *boosting*:

#### ***2.4.1 Random Forest (Bagging)***

*Random Forest* merupakan algoritma *ensemble* berbasis *bootstrap aggregating* (*bagging*) yang diperkenalkan oleh Breiman [6]. Algoritma ini membangun kumpulan pohon keputusan (*decision trees*) secara paralel dan independen [9]. Setiap pohon dibentuk dari subset sampel data acak dengan pengembalian (*sampling with replacement*), serta mengevaluasi subset fitur acak pada tiap pemisahan simpul (*node split*). Variasi antarpohon tersebut membantu mereduksi varians model dan mengurangi kerentanan terhadap *overfitting* [6]. Keputusan klasifikasi akhir ditentukan melalui mekanisme pemungutan suara terbanyak (*majority voting*):

Z-score = (X - M) / SD

di mana B adalah jumlah pohon (*n_estimators*), {T}_{b}<=ft({x}\right) adalah prediksi kelas dari pohon ke-b, dan I<=ft({\cdot }\right) merupakan fungsi indikator biner.

#### ***2.4.2 Extreme Gradient Boosting / XGBoost (Boosting)***

Berbeda dengan pembentukan paralel pada *bagging*, *Extreme Gradient Boosting* (XGBoost) yang dikembangkan oleh Chen dan Guestrin [8] menerapkan pendekatan sekuensial *boosting*. Setiap pohon keputusan tambahan dibangun untuk meminimalkan residu galat dari pohon-pohon yang telah terbentuk sebelumnya (Abdul Goffar, Eliviani dan Ayu Wulandhari 2025; Shen, Zhao dan Jiang 2023). XGBoost mengoptimalkan fungsi tujuan (*objective function*) ter-regularisasi yang memuat fungsi kerugian turunan serta penalti terhadap kompleksitas struktur daun model:

Z-score = (X - M) / SD

di mana \Omega <=ft({{f}_{t}}\right)=\gamma T+\frac{1}{2}\lambda \sum\limits_{j=1}^{T}{w}_{j}^{2} merepresentasikan penalti regularisasi untuk mengontrol jumlah daun (T) dan bobot daun ({w}_{j}). Melalui pendekatan aproksimasi ekspansi Taylor orde kedua serta optimasi berbasis matriks gradien dan Hessian, XGBoost memiliki efisiensi komputasi yang tinggi dan kapabilitas yang kuat dalam memetakan interaksi non-linear pada data tabular (Chen dan Guestrin 2016; Sinaga, Hayati dan Rahayu 2026).

#### ***2.4.3 Arsitektur Stacking Ensemble Learning***

Metode *Stacking* (*Stacked Generalization*) diperkenalkan oleh Wolpert [23] untuk memadukan beberapa model pembelajar dasar melalui model pembelajar tingkat kedua (*meta-learner*). Dalam konteks penelitian ini, *Stacking* memadukan dua pendekatan *ensemble* berbasis pohon yang berbeda mekanisme pembelajarannya, yaitu stabilitas reduksi varians dari *Random Forest* (*bagging*) dan koreksi residu terfokus dari *XGBoost* (*boosting*). Arsitektur pemodelan *Stacking* beroperasi dalam dua tingkatan:

1. **Tingkat 1 (*Base Learners*):** Model *Random Forest* dan *XGBoost* dilatih secara paralel pada ruang fitur masukan X. Melalui skema validasi silang internal K-Fold, masing-masing model menghasilkan estimasi probabilitas kelas (*class probability distribution*).

2. **Tingkat 2 (*Meta-Learner*):** Vektor probabilitas prediksi dari kedua model dasar disusun menjadi matriks fitur baru ({X}_{meta}). Selanjutnya, model pembelajar tingkat dua (*Logistic Regression*) dilatih di atas matriks probabilitas tersebut untuk menentukan kombinasi bobot keputusan terbaik dalam memprediksi kelas keluaran akhir [23].

### **2.5 Validasi Silang, Evaluasi Metrik, dan Permutation Feature Importance**

Pengujian model klasifikasi dilakukan melalui dua tahapan, yaitu validasi silang (*Stratified 5-Fold Cross-Validation*) pada data latih serta pengujian independen pada data uji (*held-out test set*). Partisi berstrata menjaga proporsi rasio antarkelas target pada setiap lipatan (*fold*) tetap proporsional dengan distribusi populasi aslinya guna memitigasi bias sampling [15].

Performa inferensi model multi-kelas dengan jumlah kelas C diukur melalui formulasi metrik formal:

1. **Accuracy (Multikelas):** Proporsi total instansi yang diklasifikasikan secara tepat dari total N sampel data uji:

Z-score = (X - M) / SD

* di mana T{P}_{c} adalah jumlah instansi kelas c yang diprediksi secara benar.

2. **Macro-Averaged Precision:** Rata-rata tidak terbobot dari presisi pada masing-masing kelas c, yang memberikan bobot setara pada setiap kategori tanpa memandang dominasi ukuran kelas:

Z-score = (X - M) / SD

3. **Macro-Averaged Recall:** Rata-rata tidak terbobot dari sensitivitas tiap kelas untuk mengukur kemampuan model menjaring seluruh kasus gangguan gizi pada setiap kelas minoritas:

Z-score = (X - M) / SD

4. **Macro-Averaged F1-Score:** Rata-rata harmonik antara *Precision* dan *Recall* makro yang dievaluasi per kelas:

Z-score = (X - M) / SD

5. **Multi-class ROC-AUC (One-vs-Rest):** Mengukur kemampuan separabilitas model dalam membedakan probabilitas kelas c terhadap gabungan kelas lainnya secara makro rata-rata.

Untuk menganalisis kontribusi variabel prediktor pada model *Stacking Ensemble*, teknik *Permutation Feature Importance* diterapkan. Breiman [6] serta Strobl et al. [22] menunjukkan bahwa metrik signifikansi bawaan pohon keputusan (*Mean Decrease in Impurity* / Gini Importance) memiliki bias sistematis terhadap fitur kontinu berkardinalitas tinggi dan tidak dapat diakses secara langsung pada meta-learner *Stacking*. Sebaliknya, *Permutation Feature Importance* mengevaluasi penurunan skor metrik (seperti *Macro F1-Score*) setelah nilai suatu fitur diacak secara acak pada data uji, sehingga mencerminkan ketergantungan nyata model terhadap variabel tersebut.

### **2.6 Telaah Penelitian Terdahulu**

Kajian terhadap literatur empiris menunjukkan beragam pendekatan dalam analisis status gizi dan stunting balita. Abdul Goffar et al. [1] mengevaluasi model *machine learning* untuk prediksi stunting pada data antropometri balita dan mengimplementasikannya ke dalam aplikasi mobile, namun belum mengkaji teknik penanganan ketidakseimbangan kelas. Sinaga et al. [20] membandingkan beberapa model *ensemble* dengan data antropometri rutin pada layanan primer, namun model diuji secara terpisah tanpa penggabungan ensemble bertingkat (*stacking*). Gustriansyah et al. [9] meneliti penerapan *Random Forest* untuk klasifikasi status gizi multikelas balita dengan ukuran sampel 200 data, namun belum mengkaji penanganan distribusi data timpang dan atribut riwayat perinatal.

Pada konteks internasional, Ayele et al. [2] dan Mgomezulu et al. [13] menunjukkan bahwa penerapan SMOTE membantu meningkatkan skor *Recall* pada deteksi malnutrisi anak pada data survei berskala besar. Bitew et al. [5] mengevaluasi performa algoritma *machine learning* berbasis pohon gradien untuk memprediksi indikator malnutrisi balita pada survei demografi kesehatan. Mengacu pada telaah tersebut, penelitian ini mengkaji penerapan metode *Stacking Ensemble* yang memadukan *Random Forest* dan *XGBoost* dengan penanganan SMOTE-NC di dalam *pipeline* validasi silang pada data latih, serta membandingkan performanya secara komparatif dengan dan tanpa SMOTE.

3. METODE PENELITIAN

### **3.1 Kerangka Kerja Penelitian**

Metodologi penelitian ini dirancang secara terstruktur dengan mengadopsi siklus pengembangan model *machine learning* analitik terapan. Alur tahapan penelitian terdiri dari enam tahapan yang berkesinambungan:

1. Tahap Identifikasi Masalah, Perumusan Tujuan, dan Studi Literatur

2. Tahap Pengumpulan dan Pembangkitan Karakteristik Dataset Balita

3. Tahap Pembagian Partisi Data (*Stratified Train-Test Split*)

4. Tahap Pra-pemrosesan Data dan Penyeimbangan Kelas (SMOTE-NC) di dalam Pipeline Validasi Silang

5. Tahap Pelatihan Model Komparatif, Optimasi Hyperparameter, dan Pembentukan Stacking Ensemble

6. Tahap Evaluasi Kinerja (Cross-Validation & Test Set), Analisis Permutation Feature Importance, serta Uji Perbandingan Statistik

Keterkaitan antar-tahap penelitian disajikan secara sistematis dalam diagram alir berikut:

**![][image1]**

### **3.2 Sumber, Karakteristik, dan Keterbatasan Asal Data**

Objek data yang digunakan dalam penelitian ini merupakan **dataset simulasi representatif (*synthetic simulation dataset*) sebanyak 1.000 sampel balita usia 0 hingga 59 bulan**. Dataset ini dibangun secara terprogram menggunakan bahasa Python untuk mereplikasi parameter biologis Buku KIA dan sistem pencatatan e-PPGBM Kementerian Kesehatan RI.

Pembangkitan data dilakukan melalui simulasi distribusi normal terpotong (*clipped Gaussian distributions*) yang diturunkan dari parameter empiris populasi balita Indonesia:

1. Usia dibangkitkan seragam dalam rentang 0 hingga 59 bulan (n=1.000).

2. Pengukuran panjang badan anak usia 0–23 bulan diperlakukan sebagai Panjang Badan Terlentang (*recumbent length*), sedangkan anak usia 24–59 bulan diperlakukan sebagai Tinggi Badan Berdiri (*stature*), sesuai protokol Permenkes RI No. 2 Tahun 2020 [12].

3. Nilai ideal pertumbuhan linear dan massa tubuh dihitung mengacu pada kurva baku WHO: {TB}_{ideal}=49,0+<=ft({{umur}^{0,82}}\right)x 2,3 dan {BB}_{ideal}=3,3+<=ft({{umur}^{0,85}}\right)x 0,45.

4. Sebanyak 22% sampel dialokasikan memiliki risiko defisit pertumbuhan perinatal (BBLR \< 2,5 kg dan penghentian ASI eksklusif) guna mencerminkan estimasi prevalensi stunting nasional.

5. Label kelas target (*ground truth*) dihitung secara deterministik mengacu pada formula baku Z-score asimetris Permenkes RI No. 2 Tahun 2020 [12], [24].

Pengenal unik id_balita dicatat hanya untuk pelacakan administratif sampel dan dikeluarkan dari seluruh matriks fitur komputasi. Tabel berikut merinci variabel prediktor masukan (*features* X) dan target klasifikasi (y):

| Peran | Nama Variabel | Tipe Data | Skala / Satuan | Keterangan Klinis |
| :---- | :---- | :---- | :---- | :---- |
| *Metadata* | id_balita | Teks | String unik | Dikeluarkan dari matriks fitur |
| **Fitur {X}_{1}** | jenis_kelamin | Kategorik | 0: Laki-laki, 1: Perempuan | Variabel demografi biologis |
| **Fitur {X}_{2}** | umur_bulan | Numerik | 0 – 59 bulan | Umur kronologis balita |
| **Fitur {X}_{3}** | berat_lahir_kg | Numerik | 1,60 – 4,30 kg | Riwayat Berat Badan Lahir (BBL) |
| **Fitur {X}_{4}** | panjang_lahir_cm | Numerik | 40,0 – 54,0 cm | Riwayat Panjang Badan Lahir (PBL) |
| **Fitur {X}_{5}** | asi_eksklusif | Kategorik | 0: Tidak, 1: Ya | Riwayat ASI eksklusif 0–6 bulan |
| **Fitur {X}_{6}** | berat_badan_kg | Numerik | 2,50 – 25,00 kg | Berat badan hasil ukur saat ini |
| **Fitur {X}_{7}** | tinggi_badan_cm | Numerik | 45,0 – 118,0 cm | Panjang/Tinggi hasil ukur saat ini |
| **Target {y}_{1}** | status_stunting_tbu | Target 1 | 4 Kategori | Sangat Pendek, Pendek, Normal, Tinggi |
| **Target {y}_{2}** | status_gizi_bbtb | Target 2 | 6 Kategori | Gizi Buruk, Kurang, Baik, Risiko Lebih, Lebih, Obesitas |
| **Target {y}_{3}** | status_berat_bbu | Target 3 | 4 Kategori | BB Sangat Kurang, Kurang, Normal, Risiko Lebih |

#### 

#### ***Distribusi Frekuensi Sampel Kelas Target (Sebelum Pembagian)***

Distribusi kelas empiris pada dataset 1.000 sampel menunjukkan ketimpangan nyata antarkategori:

* **Target 1 (TB/U):** Normal: 815 sampel (81,5%), Pendek (*Stunted*): 99 sampel (9,9%), Sangat Pendek (*Severely Stunted*): 86 sampel (8,6%), Tinggi: 0 sampel (0,0% karena parameter simulasi difokuskan pada spektrum defisit gizi). Karena kelas Tinggi tidak memiliki sampel, target TB/U beroperasi secara efektif pada 3 kelas (*3-class multi-class classification*).

* **Target 2 (BB/TB):** Gizi Baik: 812 sampel (81,2%), Gizi Kurang: 114 sampel (11,4%), Gizi Buruk: 58 sampel (5,8%), Berisiko Gizi Lebih: 16 sampel (1,6%), Gizi Lebih & Obesitas: 0 sampel.

* **Target 3 (BB/U):** Normal: 798 sampel (79,8%), BB Kurang: 128 sampel (12,8%), BB Sangat Kurang: 64 sampel (6,4%), Risiko Lebih: 10 sampel (1,0%).

Untuk kelas yang sangat langka (seperti Berisiko Gizi Lebih pada BB/TB dengan 16 sampel), pemisahan data berstrata dan nilai tetangga SMOTE (k) disesuaikan secara dinamis agar seluruh partisi validasi silang memenuhi batas minimal sampel.

### **3.3 Pembagian Partisi Data (Stratified Data Splitting)**

Pembagian data dilakukan di awal sebelum proses transformasi apa pun guna mencegah kebocoran informasi (*data leakage*):

* **Data Latih (*Training Set*):** 800 sampel (80%) dialokasikan murni untuk proses pembelajaran, optimasi hyperparameter, dan pembentukan model *Stacking*.

* **Data Uji (*Testing Set*):** 200 sampel (20%) diisolasi secara ketat sejak awal dan hanya dibuka satu kali pada tahap pengujian akhir.

Karena penelitian ini membangun **tiga model klasifikasi independen yang terpisah** (Model TB/U, Model BB/TB, dan Model BB/U), proses partisi data latih dan data uji dilakukan secara berstrata (*stratified split*) secara terpisah untuk masing-masing target, sehingga proporsi kelas minoritas pada data latih dan data uji tetap konsisten dengan distribusi populasi target yang bersangkutan.

### **3.4 Prapemrosesan Data dan Penempatan SMOTE-NC di dalam Pipeline**

Seluruh tahapan rekayasa data dienkapsulasi menggunakan kelas Pipeline dari pustaka imblearn (pustaka pendukung: scikit-learn 1.9, imbalanced-learn 0.14, xgboost 3.4):

1. **Pembersihan Data dan Imputasi:** Nilai hilang numerik diimputasi menggunakan nilai median yang dihitung (*fit*) hanya dari partisi data latih: {x}_{imputasi}=median<=ft({{X}_{train}}\right).

2. **Standardisasi Skala Fitur Numerik:** Fitur numerik diskalakan menggunakan *StandardScaler* (z=\frac{x-\mu }{\sigma }) di mana nilai rata-rata \mu dan deviasi standar \sigma dihitung murni dari data latih. **Alasan metodologis standardisasi:** Algoritma k-Nearest Neighbors (k-NN) yang menjadi basis komputasi jarak pada SMOTE-NC menggunakan metrik jarak Euclidean numerik. Jika skala tidak diseragamkan, fitur dengan rentang nilai besar (tinggi badan puluhan cm) akan mendominasi perhitungan jarak dibandingkan fitur berentang kecil (berat lahir satuan kg). Kolom kategorik biner (jenis_kelamin dan asi_eksklusif) dikecualikan dari standardisasi dan ditandai secara eksplisit sebagai atribut nominal.

3. **Penempatan SMOTE-NC pada Arsitektur Stacking:** Pada model tunggal (Random Forest dan XGBoost), SMOTE-NC ditempatkan di dalam pipeline estimator sebelum algoritma klasifikasi. **Pada arsitektur Stacking Ensemble**, penempatan SMOTE-NC dilakukan di dalam pipeline masing-masing *Base Learner* (Tingkat 1). Dengan penempatan ini, saat *StackingClassifier* menjalankan validasi silang internal (K-Fold) untuk membangkitkan probabilitas *out-of-fold*, penyeimbangan kelas sintetis hanya terjadi pada sub-lipatan latih internal, sedangkan sub-lipatan validasi internal tetap berupa data asli tanpa oversampling. Mekanisme ini mencegah meta-learner menerima probabilitas prediksi yang bias atau terlalu optimistis.

   * Parameter SMOTE-NC: random_state \= 42, sampling_strategy \= 'auto', dan nilai parameter tetangga diatur dinamis: {k}_{neighbors}=min<=ft({5,{n}_{minoritas}-1}\right) guna mengakomodasi kelas dengan frekuensi kemunculan sangat rendah.

### 

### **3.5 Perancangan Arsitektur Model dan Ruang Pencarian Hyperparameter**

Penelitian ini membangun model gabungan *Stacking Ensemble Learning* yang mengintegrasikan dua pendekatan *ensemble* berbasis pohon keputusan:

1. **Base Learner 1: Random Forest Classifier (Bagging)**

   * Parameter tuning dievaluasi menggunakan *GridSearchCV* (5-Fold CV, metrik optimasi: scoring='f1_macro'):

     * n_estimators: \[50, 100, 200\]

     * max_depth: \[5, 8, 10, None\]

     * min_samples_split: \[2, 5, 10\]

     * criterion: \[‘gini’, ‘entropy’\]

2. **Base Learner 2: Extreme Gradient Boosting / XGBoost Classifier (Boosting)**

   * Label kelas target dikodekan integer 0,1,\ldots ,K-1 sesuai ketentuan antarmuka komputasi XGBoost.

   * Parameter tuning dievaluasi menggunakan *GridSearchCV* (5-Fold CV, metrik optimasi: scoring='f1_macro'):

     * n_estimators: \[50, 100, 200\]

     * learning_rate: \[0.01, 0.05, 0.1\]

     * max_depth: \[3, 5, 7\]

     * subsample: \[0.8, 1.0\]

     * eval_metric: \[‘mlogloss’\]

3. **Meta-Learner: Logistic Regression**

   * Mengambil probabilitas prediksi kelas dari *Random Forest* dan *XGBoost* sebagai ruang fitur tingkat kedua ({X}_{meta}). Parameter *base learners* di dalam Stacking dikonfigurasi mengikuti kombinasi hyperparameter terbaik hasil eksperimen model tunggal.

   * Parameter Meta-Learner: max_iter \= 500, solver \= 'lbfgs', penalti regularisasi tetap C=1,0 (tanpa tuning tambahan guna menjaga kesederhanaan fungsi agregasi). Nilai acak seluruh proses dikunci dengan random_state \= 42.

### 

### **3.6 Skenario Pengujian, Evaluasi Metrik, dan Permutation Feature Importance**

Penelitian ini menerapkan skenario pengujian komparatif untuk mengevaluasi dampak kombinasi metode:

* **Skenario A (Baseline Tanpa SMOTE):** Melatih model *Random Forest*, *XGBoost*, dan *Stacking Ensemble* pada data latih asli yang belum diseimbangkan.

* **Skenario B (Proposed Method Dengan SMOTE-NC):** Melatih ketiga model tersebut pada data latih yang telah diseimbangkan menggunakan SMOTE-NC di dalam pipeline.

Tahapan evaluasi performa dijalankan melalui dua lapisan:

1. **Validasi Silang (Stratified 5-Fold CV pada Data Latih):** Digunakan untuk mengestimasi stabilitas performa model selama pelatihan. Hasil dilaporkan dalam format rata-rata \pm standar deviasi (Mean\pm SD).

2. **Evaluasi Akhir pada Data Uji Independen (200 Sampel):** Menjadi tolak ukur performa utama generalisasi model terhadap instansi baru.

Metrik evaluasi kuantitatif yang dihitung mencakup:

* **Confusion Matrix:** Memetakan distribusi klasifikasi per kategori.

* **Accuracy:** Dihitung sebagai (1/N) * Sigma(TP_c).

* **Macro Precision, Macro Recall, dan Macro F1-Score:** Dihitung tanpa pembobotan frekuensi agar performa pada kelas minoritas terpantau secara adil.

* **Multi-class ROC-AUC (One-vs-Rest):** Mengukur kemampuan pemisahan probabilitas model.

* **Permutation Feature Importance:** Dihitung pada model *Stacking Ensemble* menggunakan data uji dengan 10 kali repetisi acak, dengan mengukur penurunan metrik *Macro F1-Score*. Karena variabel prediktor tertentu memiliki korelasi tinggi (seperti berat lahir dengan panjang lahir, atau berat badan dengan tinggi badan), penurunan skor pentingnya dapat terbagi (*feature importance dilution*). Hal ini dianalisis secara mendalam pada Bab 4\.

### **3.7 Keterbatasan Metodologis Penelitian**

Terdapat dua batasan metodologis penting yang perlu ditegaskan dalam penelitian ini:

1. **Keterbatasan Penggunaan Data Simulasi:** Dataset yang digunakan merupakan hasil simulasi berbasis formulasi parameter klinis WHO dan Permenkes No. 2 Tahun 2020, bukan data rekam medis primer riil pasien. Meskipun parameter statistik telah disesuaikan dengan profil balita di Indonesia, dinamika distribusi galat lapangan (seperti variasi alat ukur posyandu dan pencatatan manual) belum sepenuhnya terefleksikan.

2. **Korelasi Deterministik Label terhadap Fitur (*Label Leakage / Target Overlap*):** Label status gizi dihitung secara matematis menggunakan variabel umur, jenis kelamin, dan tinggi/berat badan terkini. Akibatnya, model *machine learning* secara inheren berpotensi mempelajari kembali aturan pelabelan deterministik tersebut, yang dapat menghasilkan skor akurasi sangat tinggi dan menekan signifikansi fitur riwayat kelahiran (BBL, PBL, ASI). Untuk mengatasi keterbatasan ini secara ilmiah, penelitian ini menambahkan **eksperimen ablasi fitur prediktor riwayat perinatal**: model dilatih khusus dengan **hanya menggunakan fitur riwayat kelahiran dan umur** (tanpa menyertakan tinggi/berat badan saat ini) guna menguji kemampuan riwayat kehamilan dan perinatal dalam memproyeksikan risiko terjadinya *stunting* di masa depan.



## DAFTAR PUSTAKA

[1] E. Abdul Goffar, R. Eliviani, dan L. Ayu Wulandhari, “Stunting prediction modeling in toddlers using a machine learning approach and model implementation for mobile application,” Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi), vol. 9, no. 3, hal. 670–676, 2025. https://doi.org/10.29207/resti.v9i3.6450.

[2] Ayele, M. K., G. A. Baye, S. H. Yesuf, A. A. Engda, and E. T. Mitiku, “Predicting stunting status among under five children in Ethiopia using ensemble machine learning algorithms,” Scientific Reports, vol. 15, no. 1, art. 27907, 2025. https://doi.org/10.1038/s41598-025-03206-1.

[3] M. F. Banjar, Irawati, F. Umar, dan L. N. Hayati, “Analysis of stroke classification using random forest method,” ILKOM Jurnal Ilmiah, vol. 14, no. 3, hal. 186–193, 2022. https://doi.org/10.33096/ilkom.v14i3.1252.186-193.

[4] Bhavnani, S., D. Mukherjee, S. Bhopal, K. K. Sharma, J. Dasgupta, G. Divan, S. Soremekun, R. Roy, B. Kirkwood, and V. Patel, “The association of a novel digital tool for assessment of early childhood cognitive development, ‘DEvelopmental assessment on an E-Platform (DEEP),’ with growth in rural India: A proof of concept study,” eClinicalMedicine, vol. 37, art. 100964, 2021. https://doi.org/10.1016/j.eclinm.2021.100964.

[5] Bitew, F. H., C. S. Sparks, and S. H. Nyarko, “Machine learning algorithms for predicting undernutrition among under-five children in Ethiopia,” Public Health Nutrition, vol. 25, no. 4, hal. 844–855, 2022. https://doi.org/10.1017/S1368980021004262.

[6] Breiman, L., “Random forests,” Machine Learning, vol. 45, no. 1, hal. 5–32, 2001. https://doi.org/10.1023/A:1010933404324.

[7] Chawla, N. V., K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer, “SMOTE: Synthetic minority over-sampling technique,” Journal of Artificial Intelligence Research, vol. 16, hal. 321–357, 2002. https://doi.org/10.1613/jair.953.

[8] Chen, T., and C. Guestrin, “XGBoost: A scalable tree boosting system,” in Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, New York: ACM, hal. 785–794, 2016. https://doi.org/10.1145/2939672.2939785.

[9] R. Gustriansyah, N. Suhandi, S. Puspasari, dan A. Sanmorino, “Machine learning method to predict the toddlers’ nutritional status,” Jurnal INFOTEL, vol. 16, no. 1, hal. 32–43, 2024. https://doi.org/10.20895/infotel.v15i4.988.

[10] N. Hasdyna, R. K. Dinata, Rahmi, dan T. I. Fajri, “Hybrid machine learning for stunting prevalence: A novel comprehensive approach to its classification, prediction, and clustering optimization in Aceh, Indonesia,” Informatics, vol. 11, no. 4, art. 89, 2024. https://doi.org/10.3390/informatics11040089.

[11] Hendy, A., R. K. Ibrahim, S. M. F. Abdelaliem, A. Zaher, S. A. Alkubati, R. G. A. El-kader, and A. Hendy, “Supervised machine learning for classification and prediction of stunting among under-five Egyptian children,” BMC Pediatrics, vol. 25, no. 1, art. 681, 2025. https://doi.org/10.1186/s12887-025-06138-x.

[12] Kementerian Kesehatan Republik Indonesia, Peraturan Menteri Kesehatan Republik Indonesia Nomor 2 Tahun 2020 tentang Standar Antropometri Anak, Jakarta: Kemenkes RI, 2020.

[13] Mgomezulu, W. R., P. Thangata, B. L. Mkandawire, and N. Amoah, “Advancing predictive analytics in child malnutrition: Machine, ensemble and deep learning models with balanced class distribution for early detection of stunting and wasting,” Human Nutrition & Metabolism, vol. 38, art. 200340, 2025. https://doi.org/10.1016/j.hnm.2025.200340.

[14] T. Mulyaningsih, I. Mohanty, V. Widyaningsih, T. A. Gebremedhin, R. Miranti, dan W. H. Wiyono, “Beyond personal factors: Multilevel determinants of childhood stunting in Indonesia,” PLOS ONE, vol. 16, no. 11, art. e0260265, 2021. https://doi.org/10.1371/journal.pone.0260265.

[15] Ndagijimana, S., I. H. Kabano, E. Masabo, and J. M. Ntaganda, “Prediction of stunting among under-5 children in Rwanda using machine learning techniques,” Journal of Preventive Medicine and Public Health, vol. 56, no. 1, hal. 41–49, 2023. https://doi.org/10.3961/jpmph.22.388.

[16] R. Pratiwi, A. Pramono, dan G. Hardaningsih, “Risk factor of growth faltering in infants aged 2-12 months,” Jurnal Gizi Indonesia (The Indonesian Journal of Nutrition), vol. 10, no. 1, hal. 72–79, 2021. https://doi.org/10.14710/jgi.10.1.72-79.

[17] E. R. Puspita dan M. D. Kartikasari, “Identifying the cluster of families at risk of stunting in Yogyakarta using hierarchical and non-hierarchical approach,” Jurnal Ilmiah Kursor, vol. 12, no. 4, hal. 185–194, 2024. https://doi.org/10.21107/kursor.v12i4.358.

[18] Y. Religia, A. Nugroho, dan W. Hadikristanto, “Analisis perbandingan algoritma optimasi pada random forest untuk klasifikasi data bank marketing,” Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi), vol. 5, no. 1, hal. 187–192, 2021. https://doi.org/10.29207/resti.v5i1.2813.

[19] Shen, H., H. Zhao, and Y. Jiang, “Machine learning algorithms for predicting stunting among under-five children in Papua New Guinea,” Children, vol. 10, no. 10, art. 1638, 2023. https://doi.org/10.3390/children10101638.

[20] M. D. Sinaga, R. S. Hayati, dan N. Rahayu, “Comparative evaluation of ensemble machine learning models for child stunting prediction using routine anthropometric data in Indonesia,” JUITA: Jurnal Informatika, vol. 14, no. 2, hal. 1–10, 2026. https://doi.org/10.30595/juita.v14i2.29709.

[21] Sinharoy, S., H. Reese, T. Clasen, and S. S. Sinharoy, “Applying machine learning to predict stunting in children under 5 years old based on water, sanitation and hygiene behaviors and infrastructure,” PLOS ONE, vol. 21, no. 3, art. e0343796, 2026. https://doi.org/10.1371/journal.pone.0343796.

[22] Strobl, C., A.-L. Boulesteix, A. Zeileis, and T. Hothorn, “Bias in random forest variable importance measures: Illustrations, sources and a solution,” BMC Bioinformatics, vol. 8, art. 25, 2007. https://doi.org/10.1186/1471-2105-8-25.

[23] Wolpert, D. H., “Stacked generalization,” Neural Networks, vol. 5, no. 2, hal. 241–259, 1992. https://doi.org/10.1016/S0893-6080(05)80023-1.

[24] World Health Organization, WHO Child Growth Standards: Length/Height-for-Age, Weight-for-Age, Weight-for-Length, Weight-for-Height and Body Mass Index-for-Age: Methods and Development, Geneva: World Health Organization, 2006.