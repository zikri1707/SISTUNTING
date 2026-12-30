# PechaKucha 20×20 — Bahasa Indonesia
**Format:** 20 Slide × 20 Detik = **6 Menit 40 Detik**
**Judul Skripsi:** Klasifikasi Status Gizi dan Deteksi Risiko Stunting pada Balita Menggunakan *Stacking Ensemble* (Random Forest dan XGBoost) dengan Penanganan SMOTE-NC
**Penyaji:** Zikri Zildan (Universitas Gunadarma)

> **Tips Penyajian:** Setiap slide otomatis berganti setiap 20 detik. Tampilkan **1 visual utama** (gambar, grafik, atau diagram) dengan teks seminimal mungkin, lalu bacakan naskah (~45–55 kata) dengan tempo tenang.

---

## Slide 1: Pembuka & Identitas (00:00 – 00:20)
- **Visual:** Foto/ilustrasi balita sehat & judul singkat *"Deteksi Dini Stunting dengan AI"*, nama, dan logo Universitas Gunadarma.
- **Narasi:**
  > Selamat pagi/siang Bapak dan Ibu. Saya Zikri Zildan dari Universitas Gunadarma. Hari ini saya akan mempresentasikan penelitian saya tentang klasifikasi status gizi dan deteksi risiko *stunting* pada balita menggunakan pendekatan *Stacking Ensemble* dan SMOTE-NC.

## Slide 2: Mengapa Stunting Penting? (00:20 – 00:40)
- **Visual:** Ilustrasi perbandingan pertumbuhan anak normal vs *stunted* + angka besar *"1.000 Hari Pertama Kehidupan"*.
- **Narasi:**
  > *Stunting* bukan sekadar masalah tinggi badan, melainkan gangguan pertumbuhan kronis akibat kekurangan gizi sejak dini. Dampaknya bersifat jangka panjang terhadap perkembangan kognitif, kesehatan, dan produktivitas anak di masa depan.

## Slide 3: Masalah di Lapangan (00:40 – 01:00)
- **Visual:** Foto Posyandu / pengukuran manual (timbangan & meteran) dengan ikon tanda tanya.
- **Narasi:**
  > Di lapangan, kader Posyandu dan tenaga kesehatan masih sering melakukan pencatatan dan klasifikasi status gizi secara manual. Proses ini memakan waktu, rentan terhadap kesalahan manusia, dan berisiko membuat deteksi dini terlambat.

## Slide 4: Solusi yang Ditawarkan (01:00 – 01:20)
- **Visual:** Diagram sederhana: *Data Antropometri → Machine Learning → Deteksi Risiko Stunting*.
- **Narasi:**
  > Oleh karena itu, penelitian ini menghadirkan sistem klasifikasi otomatis berbasis *Machine Learning*. Tujuannya adalah membantu tenaga kesehatan memetakan status gizi balita secara cepat, objektif, dan akurat hanya dari data antropometri dasar.

## Slide 5: Rumusan Masalah & Tujuan (01:20 – 01:40)
- **Visual:** 2 ikon besar: *(1) Ketidakseimbangan Data* & *(2) Akurasi Model*.
- **Narasi:**
  > Ada dua tantangan utama yang kami jawab: bagaimana menangani ketidakseimbangan kelas pada data balita, dan bagaimana menggabungkan dua algoritma kuat—Random Forest dan XGBoost—agar performa prediksinya lebih optimal.

## Slide 6: Dataset Penelitian (01:40 – 02:00)
- **Visual:** Infografis: **1.000 Data Balita** (800 Data Latih, 200 Data Uji) dengan fitur Umur, Jenis Kelamin, Berat, dan Tinggi Badan.
- **Narasi:**
  > Kami menggunakan dataset status gizi balita sebanyak 1.000 sampel, yang dibagi menjadi 800 data latih dan 200 data uji. Fitur utamanya meliputi umur dalam bulan, jenis kelamin, berat badan, dan tinggi badan.

## Slide 7: Tiga Indikator Antropometri (02:00 – 02:20)
- **Visual:** 3 kartu ikon: **TB/U** (Stunting), **BB/U** (Berat Badan), dan **BB/TB** (Gizi Akut/Wasting).
- **Narasi:**
  > Klasifikasi dilakukan pada tiga indikator standar WHO: Tinggi Badan menurut Umur untuk mendeteksi *stunting*, Berat Badan menurut Umur untuk gizi kurang, serta Berat Badan menurut Tinggi Badan untuk mendeteksi *wasting*.

## Slide 8: Masalah Ketidakseimbangan Kelas (02:20 – 02:40)
- **Visual:** Grafik batang miring (*imbalanced*): Normal (638) jauh lebih tinggi dibanding *Stunted* (86) dan *Severely Stunted* (76).
- **Narasi:**
  > Pada data latih, kelas Normal mendominasi hingga 638 data, sedangkan kelas *Stunted* dan *Severely Stunted* sangat sedikit. Jika dibiarkan, model akan bias dan gagal mengenali balita yang justru paling membutuhkan penanganan.

## Slide 9: Penanganan dengan SMOTE-NC (02:40 – 03:00)
- **Visual:** Grafik batang sebelum vs sesudah SMOTE-NC (semua kelas menjadi seimbang: 638 : 638 : 638).
- **Narasi:**
  > Untuk mengatasi ketimpangan ini, kami menerapkan SMOTE-NC pada data latih. Berbeda dengan SMOTE biasa, SMOTE-NC mampu menghasilkan sampel sintetis secara akurat untuk data campuran numerik dan kategorikal seperti jenis kelamin.

## Slide 10: Mengapa Stacking Ensemble? (03:00 – 03:20)
- **Visual:** Ilustrasi 2 ahli (Random Forest + XGBoost) digabung oleh 1 pengambil keputusan (*Meta-Learner*).
- **Narasi:**
  > Alih-alih bergantung pada satu model saja, kami menggunakan *Stacking Ensemble*. Ide dasarnya adalah menggabungkan kekuatan dua algoritma berbeda agar saling melengkapi dan mengurangi kesalahan prediksi tunggal.

## Slide 11: Arsitektur Model (03:20 – 03:40)
- **Visual:** Diagram alur: *Base Learners (Random Forest + XGBoost) → Meta-Learner (Logistic Regression) → Prediksi Akhir*.
- **Narasi:**
  > Arsitektur kami terdiri dari Random Forest dan XGBoost sebagai *base learners* di lapisan pertama. Hasil probabilitas dari kedua model tersebut kemudian dipelajari oleh *Logistic Regression* sebagai *meta-learner* untuk menghasilkan keputusan akhir.

## Slide 12: Skenario Pengujian (03:40 – 04:00)
- **Visual:** Tabel perbandingan ringkas: **Skenario A (Tanpa SMOTE-NC)** vs **Skenario B (Dengan SMOTE-NC)**.
- **Narasi:**
  > Untuk membuktikan efektivitas metode, kami menguji seluruh model dalam dua skenario: Skenario A tanpa penanganan *imbalance*, dan Skenario B menggunakan SMOTE-NC, lengkap dengan *5-fold Cross-Validation*.

## Slide 13: Metrik Evaluasi (04:00 – 04:20)
- **Visual:** 4 ikon metrik: *Accuracy, Precision, Macro F1-Score, ROC-AUC*.
- **Narasi:**
  > Karena data awal tidak seimbang, kami tidak hanya melihat akurasi. Kami memprioritaskan *Macro F1-Score* dan *ROC-AUC* untuk memastikan model bekerja adil di seluruh kelas, termasuk kelas minoritas.

## Slide 14: Hasil Eksperimen — Dampak SMOTE-NC (04:20 – 04:40)
- **Visual:** Grafik perbandingan *Macro F1-Score* sebelum dan sesudah SMOTE-NC.
- **Narasi:**
  > Hasil eksperimen menunjukkan bahwa penerapan SMOTE-NC meningkatkan kemampuan model dalam mendeteksi kelas *Stunted* dan *Severely Stunted* secara signifikan dibandingkan model yang dilatih tanpa penyeimbangan data.

## Slide 15: Performa Stacking Ensemble (04:40 – 05:00)
- **Visual:** Grafik perbandingan Random Forest vs XGBoost vs Stacking Ensemble.
- **Narasi:**
  > Ketika dibandingkan dengan model tunggal, *Stacking Ensemble* mampu memberikan performa yang lebih stabil dan konsisten di berbagai indikator status gizi, membuktikan bahwa kombinasi dua model menghasilkan keputusan yang lebih tangguh.

## Slide 16: Fitur Paling Berpengaruh (05:00 – 05:20)
- **Visual:** Grafik *Feature Importance* (Tinggi Badan, Umur, Berat Badan, Jenis Kelamin).
- **Narasi:**
  > Analisis *feature importance* menunjukkan bahwa tinggi badan dan umur merupakan faktor paling dominan dalam menentukan risiko *stunting*, yang sejalan dengan standar medis antropometri WHO.

## Slide 17: Implementasi Sistem Web (05:20 – 05:40)
- **Visual:** *Screenshot* antarmuka aplikasi web (`app.py`) — form input data balita & hasil prediksi.
- **Narasi:**
  > Model terbaik tidak hanya berhenti di atas kertas. Kami mengimplementasikannya ke dalam aplikasi web interaktif sehingga kader Posyandu atau orang tua dapat memasukkan data balita dan langsung melihat hasil deteksi risikonya.

## Slide 18: Manfaat & Dampak Nyata (05:40 – 06:00)
- **Visual:** Foto ibu, balita, dan tenaga kesehatan tersenyum dengan ikon centang hijau.
- **Narasi:**
  > Dengan sistem ini, proses skrining status gizi menjadi jauh lebih cepat dan terstandarisasi. Tenaga kesehatan dapat segera memprioritaskan intervensi gizi bagi balita yang terdeteksi berisiko tinggi.

## Slide 19: Kesimpulan & Pengembangan ke Depan (06:00 – 06:20)
- **Visual:** 3 poin singkat: *(1) SMOTE-NC Efektif, (2) Stacking Tangguh, (3) Siap Pakai* + rencana integrasi data riwayat imunisasi.
- **Narasi:**
  > Kesimpulannya, kombinasi *Stacking Ensemble* dan SMOTE-NC efektif untuk klasifikasi status gizi dan deteksi dini *stunting*. Ke depannya, sistem ini dapat dikembangkan dengan menambahkan data riwayat asupan gizi dan imunisasi.

## Slide 20: Penutup & Terima Kasih (06:20 – 06:40)
- **Visual:** Tulisan besar **"Terima Kasih"** + kontak/QR Code aplikasi atau repositori.
- **Narasi:**
  > Demikian presentasi dari saya. Semoga penelitian ini dapat berkontribusi nyata dalam upaya pencegahan *stunting* di Indonesia. Terima kasih atas perhatian Bapak dan Ibu, saya siap menerima pertanyaan.
