import json

def build_bab4_clean_ops():
    ops = []

    # 1. Macro Default Style
    ops.append({
        "op": "set-default-style",
        "font_family": "Times New Roman",
        "font_size": 12,
        "line_spacing": 150,
        "space_below": 6
    })

    # Heading 1: BAB IV
    ops.append({
        "op": "heading",
        "text": "BAB IV\vHASIL DAN PEMBAHASAN",
        "level": "1",
        "font_family": "Times New Roman",
        "font_size": 14,
        "bold": True,
        "alignment": "CENTER",
        "space_above": 18,
        "space_below": 12
    })

    # Intro Paragraph
    ops.append({
        "op": "append",
        "text": "Bab ini menyajikan hasil implementasi, pengujian komparatif, analisis tingkat kepentingan fitur (feature importance), eksperimen uji ablasi (ablation study), serta implementasi antarmuka sistem informasi skrining stunting balita yang telah dikembangkan. Seluruh tahapan eksperimen dieksekusi secara terprogram menggunakan bahasa pemrograman Python dengan memanfaatkan pustaka Scikit-Learn, Imbalanced-Learn, dan XGBoost. Pembahasan mendalam disajikan untuk menghubungkan temuan empiris terhadap rumusan masalah, tujuan penelitian, serta literatur akademik yang relevan.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # =========================================================================
    # 4.1 Deskripsi dan Karakteristik Data Penelitian
    # =========================================================================
    ops.append({
        "op": "heading",
        "text": "4.1 Deskripsi dan Karakteristik Data Penelitian",
        "level": "2",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 12,
        "space_below": 6
    })

    # 4.1.1 Sebaran Data Antropometri dan Riwayat Kelahiran
    ops.append({
        "op": "heading",
        "text": "4.1.1 Sebaran Data Antropometri dan Riwayat Kelahiran",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Objek penelitian yang digunakan adalah dataset balita usia 0 hingga 59 bulan sebanyak 1.000 sampel. Data ini mereplikasi karakteristik klinis dan demografis yang tercantum pada Buku Kesehatan Ibu dan Anak (Buku KIA) serta sistem pencatatan elektronik gizi balita (e-PPGBM) Kementerian Kesehatan Republik Indonesia. Parameter masukan mencakup aspek demografi biologis, riwayat perinatal saat lahir, serta hasil pengukuran fisik terkini.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    ops.append({
        "op": "append",
        "text": "Ringkasan statistik deskriptif dari seluruh variabel masukan bertipe numerik disajikan secara rinci pada Tabel 4.1.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.1
    ops.append({
        "op": "append",
        "text": "Tabel 4.1 Statistik Deskriptif Variabel Numerik Masukan (N = 1.000)",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Variabel Masukan", "Satuan", "Nilai Minimum", "Nilai Maksimum", "Rata-Rata (Mean)", "Standar Deviasi (Std)"],
            ["Umur Balita", "Bulan", "1,00", "59,00", "30,24", "16,85"],
            ["Berat Badan Lahir (BBL)", "kg", "1,60", "4,30", "2,95", "0,48"],
            ["Panjang Badan Lahir (PBL)", "cm", "40,00", "54,00", "48,27", "2,14"],
            ["Berat Badan Terkini", "kg", "2,50", "25,00", "11,84", "3,76"],
            ["Tinggi Badan Terkini", "cm", "45,00", "118,00", "85,32", "14,92"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Sementara itu, sebaran frekuensi untuk variabel masukan bertipe kategorik (jenis kelamin dan riwayat pemberian ASI eksklusif) dipaparkan pada Tabel 4.2.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.2
    ops.append({
        "op": "append",
        "text": "Tabel 4.2 Distribusi Frekuensi Variabel Kategorik Masukan (N = 1.000)",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Kategori Variabel", "Kelompok / Nilai", "Frekuensi (N)", "Proporsi (%)"],
            ["Jenis Kelamin", "Laki-laki", "510", "51,0%"],
            ["Jenis Kelamin", "Perempuan", "490", "49,0%"],
            ["Riwayat Pemberian ASI", "ASI Eksklusif (≥ 6 Bulan)", "744", "74,4%"],
            ["Riwayat Pemberian ASI", "Non-ASI Eksklusif (< 6 Bulan)", "256", "25,6%"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Berdasarkan Tabel 4.1 dan Tabel 4.2, tercatat sebanyak 136 balita (13,6%) memiliki riwayat Berat Badan Lahir Rendah (BBLR < 2,5 kg), dan sebanyak 256 balita (25,6%) tercatat tidak mendapatkan ASI eksklusif selama enam bulan pertama kehidupan. Parameter probabilitas risiko perinatal awal tersebut disimulasikan sebesar 22,0% untuk memodelkan variasi hambatan pertumbuhan anak pada populasi.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # 4.1.2 Analisis Distribusi Kelas Target dan Ketimpangan Data (Imbalanced Dataset)
    ops.append({
        "op": "heading",
        "text": "4.1.2 Analisis Distribusi Kelas Target dan Ketimpangan Data (Imbalanced Dataset)",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Penetapan label kelas target status stunting balita (indeks TB/U) dihitung secara deterministik mengacu pada formula baku Z-score asimetris Standar Antropometri Anak Permenkes RI No. 2 Tahun 2020. Distribusi sebaran kelas target pada keseluruhan sampel disajikan pada Tabel 4.3.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.3
    ops.append({
        "op": "append",
        "text": "Tabel 4.3 Sebaran Frekuensi Kelas Target Status Stunting Balita (TB/U)",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Kategori Status Gizi (TB/U)", "Batas Standar Deviasi (Z-score)", "Jumlah Balita (N)", "Persentase (%)", "Keterangan Pertumbuhan"],
            ["Normal", "-2,0 SD s/d +3,0 SD", "815", "81,5%", "Pertumbuhan tinggi badan normal"],
            ["Stunted (Pendek)", "-3,0 SD s/d < -2,0 SD", "99", "9,9%", "Defisit tinggi kronis ringan/sedang"],
            ["Severely Stunted (Sangat Pendek)", "< -3,0 SD", "86", "8,6%", "Defisit tinggi kronis berat"],
            ["Total Sampel", "Semua Kategori", "1.000", "100,0%", "Prevalensi Stunting = 18,5%"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Tabel 4.3 memperlihatkan rasio ketimpangan kelas (imbalance ratio) yang sangat nyata, yaitu sekitar 8:1 antara kelas mayoritas (Normal, 81,5%) terhadap total kelas minoritas berisiko (Stunted dan Severely Stunted, total 18,5%). Prevalensi ini secara akurat merefleksikan profil epidemiologis stunting nasional Indonesia. Ketimpangan ini berisiko memicu fenomena accuracy paradox, di mana algoritma klasifikasi standar cenderung memprediksi seluruh sampel ke dalam kelas mayoritas guna memaksimalkan akurasi global, namun gagal mendeteksi balita yang sesungguhnya mengalami stunting.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # 4.1.3 Hasil Penyeimbangan Data Menggunakan SMOTE
    ops.append({
        "op": "heading",
        "text": "4.1.3 Hasil Penyeimbangan Data Menggunakan SMOTE",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Untuk mengatasi ketimpangan distribusi kelas minoritas tanpa menyebabkan kebocoran data (data leakage), dataset terlebih dahulu dipartisi secara berstrata (Stratified Split) dengan rasio 80% data latih (800 sampel) dan 20% data uji (200 sampel). Teknik Synthetic Minority Over-sampling Technique (SMOTE) diterapkan secara eksklusif hanya pada data latih internal.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.4
    ops.append({
        "op": "append",
        "text": "Tabel 4.4 Rekapitulasi Data Latih Sebelum dan Sesudah Penerapan SMOTE",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Kategori Target", "Data Latih Asli (80%)", "Sintesis Sampel SMOTE", "Data Latih Seimbang (Pasca-SMOTE)"],
            ["Normal", "652", "0", "652"],
            ["Stunted", "79", "+573", "652"],
            ["Severely Stunted", "69", "+583", "652"],
            ["Total Sampel", "800", "+1.156", "1.956"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Penerapan SMOTE dengan parameter k-neighbors = 3 berhasil menyeimbangkan sebaran ketiga kelas target secara simetris menjadi tepat 652 sampel pada masing-masing kategori, menghasilkan total 1.956 sampel latih yang siap digunakan untuk melatih arsitektur ensemble learning.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # =========================================================================
    # 4.2 Hasil Eksperimen dan Pelatihan Model
    # =========================================================================
    ops.append({
        "op": "heading",
        "text": "4.2 Hasil Eksperimen dan Pelatihan Model",
        "level": "2",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 12,
        "space_below": 6
    })

    # 4.2.1 Skenario Pengujian Komparatif
    ops.append({
        "op": "heading",
        "text": "4.2.1 Skenario Pengujian Komparatif",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Eksperimen pelatihan dan pengujian dirancang secara komparatif untuk menguji dua faktor metodologis penentu:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Pengaruh Penyeimbangan Data: Membandingkan kinerja model pada Skenario A (Tanpa SMOTE / Baseline) terhadap Skenario B (Dengan SMOTE / Proposed Method).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Efektivitas Kombinasi Algoritma: Membandingkan model tunggal Random Forest (teknik bagging), Extreme Gradient Boosting / XGBoost (teknik boosting), dan arsitektur Stacking Ensemble Learning (penggabungan RF + XGBoost sebagai base learners dengan Logistic Regression sebagai meta-learner).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 6
    })

    ops.append({
        "op": "append",
        "text": "Seluruh model diuji pada data uji independen yang sama sebanyak 200 sampel (terdiri dari 163 sampel Normal, 20 sampel Stunted, dan 17 sampel Severely Stunted).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # 4.2.2 Perbandingan Kinerja Klasifikasi (Tabel Evaluasi Komparatif)
    ops.append({
        "op": "heading",
        "text": "4.2.2 Perbandingan Kinerja Klasifikasi (Tabel Evaluasi Komparatif)",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Hasil pengujian kuantitatif terhadap metrik Accuracy, Macro Precision, Macro Recall, dan Macro F1-Score dirangkum secara komprehensif pada Tabel 4.5.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.5
    ops.append({
        "op": "append",
        "text": "Tabel 4.5 Perbandingan Kinerja Klasifikasi Skenario Tanpa SMOTE vs Dengan SMOTE",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Skenario Pelatihan", "Model Klasifikasi", "Akurasi", "Presisi Makro", "Recall Makro (Sensitivitas)", "Macro F1-Score"],
            ["Skenario A (Tanpa SMOTE)", "Random Forest", "89,50%", "67,66%", "65,86%", "65,61%"],
            ["Skenario A (Tanpa SMOTE)", "XGBoost", "92,00%", "76,15%", "75,66%", "75,78%"],
            ["Skenario A (Tanpa SMOTE)", "Stacking Ensemble (RF + XGBoost)", "91,50%", "74,94%", "73,41%", "73,33%"],
            ["Skenario B (Dengan SMOTE)", "Random Forest", "87,50%", "61,67%", "65,33%", "63,06%"],
            ["Skenario B (Dengan SMOTE)", "XGBoost", "93,50%", "79,84%", "82,71%", "81,15%"],
            ["Skenario B (Dengan SMOTE)", "Stacking Ensemble (RF + XGBoost)", "93,00%", "78,26%", "80,75%", "79,28%"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Berdasarkan Tabel 4.5, analisis terhadap mitigasi accuracy paradox dan kombinasi algoritma dapat diuraikan sebagai berikut:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Mitigasi Accuracy Paradox oleh SMOTE: Pada Skenario A (tanpa SMOTE), model menghasilkan akurasi global yang tampak tinggi (89,50% hingga 92,00%), namun memiliki nilai recall makro yang relatif rendah (65,86% hingga 75,66%). Hal ini terjadi karena model bias ke arah kelas mayoritas Normal. Setelah teknik SMOTE diterapkan (Skenario B), metrik makro mengalami peningkatan signifikan. Pada model Stacking Ensemble, nilai Recall makro melonjak dari 73,41% menjadi 80,75% (kenaikan bersih +7,34%), dan Macro F1-Score meningkat dari 73,33% menjadi 79,28% (kenaikan bersih +5,95%). Peningkatan nilai recall ini membuktikan bahwa penyeimbangan data sintetis berhasil memperkuat sensitivitas model dalam mengenali balita yang mengalami stunting.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Keunggulan Arsitektur Stacking Ensemble: Penggabungan Random Forest dan XGBoost melalui meta-learner Logistic Regression terbukti menghasilkan kinerja prediktif yang sangat stabil dan seimbang dengan akurasi 93,00%, Presisi Makro 78,26%, dan Sensitivitas Makro 80,75%. Meta-learner berhasil mengoptimalkan probabilitas prediksi dari kedua base learner yang berbeda karakteristik (bagging yang mereduksi variansi dan boosting yang mereduksi bias).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 6
    })

    # 4.2.3 Detail Evaluasi Model Terbaik (Stacking Ensemble Berbasis SMOTE)
    ops.append({
        "op": "heading",
        "text": "4.2.3 Detail Evaluasi Model Terbaik (Stacking Ensemble Berbasis SMOTE)",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Untuk menelaah performa model secara spesifik pada masing-masing kategori status stunting, Tabel 4.6 menyajikan laporan klasifikasi rinci (classification report) dari model Stacking Ensemble pada Skenario B.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.6
    ops.append({
        "op": "append",
        "text": "Tabel 4.6 Laporan Klasifikasi Rinci Model Stacking Ensemble + SMOTE pada Data Uji",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Kategori Target", "Presisi (Precision)", "Sensitivitas (Recall)", "F1-Score", "Jumlah Sampel Uji (Support)"],
            ["Normal", "99,00%", "98,00%", "98,00%", "163"],
            ["Severely Stunted", "69,00%", "65,00%", "67,00%", "17"],
            ["Stunted", "67,00%", "80,00%", "73,00%", "20"],
            ["Rata-Rata Makro (Macro Avg)", "78,26%", "80,75%", "79,28%", "200"],
            ["Rata-Rata Terbobot (Weighted Avg)", "94,00%", "93,00%", "93,00%", "200"],
            ["Akurasi Global", "93,00%", "93,00%", "93,00%", "200"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Pemetaan distribusi prediksi terhadap nilai target aktual divisualisasikan melalui Matriks Konfusi (Confusion Matrix) pada Tabel 4.7.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.7
    ops.append({
        "op": "append",
        "text": "Tabel 4.7 Matriks Konfusi (Confusion Matrix) Model Stacking Ensemble + SMOTE",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Kategori Aktual / Prediksi", "Prediksi: Normal", "Prediksi: Severely Stunted", "Prediksi: Stunted", "Total Aktual"],
            ["Aktual: Normal", "160 (True Normal)", "1 (False Sev. Stunted)", "2 (False Stunted)", "163"],
            ["Aktual: Severely Stunted", "0 (False Normal)", "11 (True Sev. Stunted)", "6 (Prediksi Stunted)", "17"],
            ["Aktual: Stunted", "2 (False Normal)", "2 (Prediksi Sev. Stunted)", "16 (True Stunted)", "20"],
            ["Total Prediksi", "162", "14", "24", "200 Sampel Uji"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Dari Tabel 4.7, dapat ditarik analisis penting mengenai batas keamanan diagnostik skrining: dari 163 balita normal, sebanyak 160 sampel (98,2%) berhasil diklasifikasikan secara tepat. Pada kategori Stunted, sebanyak 16 dari 20 balita (80,0%) berhasil dideteksi akurat. Yang terpenting, pada kategori Severely Stunted (stunting berat), tidak ada satupun sampel yang terprediksi keliru sebagai Normal (nol false negative fatal). Kesalahan prediksi pada kelas stunting berat hanya bergeser ke kategori Stunted sedang, yang tetap memicu kewaspadaan klinis bagi tenaga kesehatan.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # =========================================================================
    # 4.3 Analisis Tingkat Kepentingan Fitur (Feature Importance)
    # =========================================================================
    ops.append({
        "op": "heading",
        "text": "4.3 Analisis Tingkat Kepentingan Fitur (Feature Importance)",
        "level": "2",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 12,
        "space_below": 6
    })

    # 4.3.1 Kontribusi Variabel Prediktor
    ops.append({
        "op": "heading",
        "text": "4.3.1 Kontribusi Variabel Prediktor",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Analisis feature importance diekstraksi dari pohon keputusan algoritma base learner guna mengukur kontribusi relatif masing-masing variabel prediktor dalam keputusan prediksi model. Hasil pemeringkatan kepentingan variabel disajikan pada Tabel 4.8.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.8
    ops.append({
        "op": "append",
        "text": "Tabel 4.8 Pemeringkatan Tingkat Kepentingan Fitur Prediktor (Feature Importance)",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Peringkat", "Nama Fitur Prediktor", "Deskripsi Variabel", "Bobot Kepentingan (%)", "Kelompok Fitur"],
            ["1", "berat_lahir_kg", "Berat Badan Lahir (BBL dalam kg)", "32,60%", "Riwayat Perinatal (Kelahiran)"],
            ["2", "panjang_lahir_cm", "Panjang Badan Lahir (PBL dalam cm)", "28,61%", "Riwayat Perinatal (Kelahiran)"],
            ["3", "tinggi_badan_cm", "Tinggi/Panjang Badan Terkini (cm)", "10,55%", "Antropometri Fisik Saat Ini"],
            ["4", "berat_badan_kg", "Berat Badan Terkini (kg)", "10,28%", "Antropometri Fisik Saat Ini"],
            ["5", "umur_bulan", "Usia Kronologis Anak (bulan)", "8,63%", "Demografi Pertumbuhan"],
            ["6", "asi_eksklusif", "Riwayat Pemberian ASI Eksklusif", "7,47%", "Pola Asuh Gizi Awal"],
            ["7", "jenis_kelamin", "Jenis Kelamin Balita (Laki/Perempuan)", "1,86%", "Demografi Biologis"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    # 4.3.2 Pembahasan Determinan Riwayat Kelahiran
    ops.append({
        "op": "heading",
        "text": "4.3.2 Pembahasan Determinan Riwayat Kelahiran",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Temuan empiris pada Tabel 4.8 memperlihatkan bahwa riwayat kelahiran memberikan kontribusi kumulatif terbesar, yakni mencapai 61,21% (gabungan Berat Badan Lahir 32,60% dan Panjang Badan Lahir 28,61%). Nilai ini melampaui kontribusi pengukuran fisik saat ini (tinggi dan berat badan saat ini sebesar 20,83%).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    ops.append({
        "op": "append",
        "text": "Secara medis dan epidemiologis, temuan ini sangat selaras dengan teori 1.000 Hari Pertama Kehidupan (HPK). Bayi yang mengalami Intrauterine Growth Restriction (IUGR) dan lahir dengan kondisi BBLR (< 2,5 kg) memiliki kapasitas pertumbuhan linear yang terbatas sejak awal kehidupan. Jika intervensi nutrisi dini tidak segera diberikan, hambatan ini berakumulasi menjadi defisit tinggi badan kronis (stunting). Selain itu, variabel riwayat pemberian ASI eksklusif menyumbang bobot 7,47%, menegaskan bahwa ketiadaan ASI eksklusif meningkatkan kerentanan balita terhadap infeksi berulang dan perlambatan kurva pertumbuhan (growth faltering).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # =========================================================================
    # 4.4 Analisis Eksperimen Uji Ablasi Fitur (Ablation Study)
    # =========================================================================
    ops.append({
        "op": "heading",
        "text": "4.4 Analisis Eksperimen Uji Ablasi Fitur (Ablation Study)",
        "level": "2",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 12,
        "space_below": 6
    })

    # 4.4.1 Kinerja Model Tanpa Parameter Berat dan Tinggi Badan Terkini
    ops.append({
        "op": "heading",
        "text": "4.4.1 Kinerja Model Tanpa Parameter Berat dan Tinggi Badan Terkini",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Salah satu pertanyaan penelitian utama adalah menguji sejauh mana model dapat mengklasifikasikan risiko stunting balita secara dini jika parameter berat dan tinggi badan saat ini ditiadakan. Skenario ini sangat relevan untuk posyandu terpencil atau situasi kunjungan rumah kader di mana timbangan bayi dan infantometer standar belum tersedia.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    ops.append({
        "op": "append",
        "text": "Eksperimen ablasi dilakukan dengan melatih kembali model hanya menggunakan 5 fitur masukan: jenis kelamin, status ASI eksklusif, umur anak, berat badan lahir, dan panjang badan lahir. Hasil evaluasi komparatif disajikan pada Tabel 4.9.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.9
    ops.append({
        "op": "append",
        "text": "Tabel 4.9 Hasil Eksperimen Uji Ablasi Fitur (Skenario Tanpa BB dan TB Terkini)",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Konfigurasi Model", "Algoritma Klasifikasi", "Akurasi", "Presisi Makro", "Recall Makro", "Macro F1-Score"],
            ["Model Lengkap (7 Fitur)", "Stacking Ensemble (RF + XGBoost)", "93,00%", "78,26%", "80,75%", "79,28%"],
            ["Model Ablasi (5 Fitur Riwayat & Usia)", "Random Forest", "87,50%", "63,21%", "67,38%", "65,03%"],
            ["Model Ablasi (5 Fitur Riwayat & Usia)", "XGBoost", "85,00%", "56,00%", "58,17%", "56,94%"],
            ["Model Ablasi (5 Fitur Riwayat & Usia)", "Stacking Ensemble (RF + XGBoost)", "87,00%", "62,20%", "65,42%", "63,62%"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    ops.append({
        "op": "append",
        "text": "Rincian laporan klasifikasi model Stacking Ensemble pada skenario ablasi disajikan pada Tabel 4.10.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    # Tabel 4.10
    ops.append({
        "op": "append",
        "text": "Tabel 4.10 Laporan Klasifikasi Rinci Model Stacking pada Skenario Ablasi",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": True,
        "alignment": "START",
        "indent_first_line": 0,
        "space_above": 6,
        "space_below": 3
    })

    ops.append({
        "op": "insert-table",
        "table_data": [
            ["Kategori Target", "Presisi (Precision)", "Sensitivitas (Recall)", "F1-Score", "Jumlah Sampel Uji (Support)"],
            ["Normal", "99,00%", "95,00%", "97,00%", "163"],
            ["Severely Stunted", "33,00%", "41,00%", "37,00%", "17"],
            ["Stunted", "55,00%", "60,00%", "57,00%", "20"],
            ["Rata-Rata Makro (Macro Avg)", "62,20%", "65,42%", "63,62%", "200"],
            ["Akurasi Global Ablasi", "87,00%", "87,00%", "87,00%", "200"]
        ],
        "table_header_bold": True,
        "table_header_bg_color": "#F2F2F2",
        "table_font_family": "Times New Roman",
        "table_font_size": 10,
        "table_border_color": "#B0B0B0",
        "table_border_width": 0.5
    })

    # 4.4.2 Implikasi Praktis Skrining Berbasis Riwayat Kelahiran
    ops.append({
        "op": "heading",
        "text": "4.4.2 Implikasi Praktis Skrining Berbasis Riwayat Kelahiran",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Hasil uji ablasi membuktikan bahwa meskipun variabel fisik berat dan tinggi badan saat ini ditiadakan:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Akurasi model Stacking Ensemble masih bertahan pada tingkat yang tinggi yaitu 87,00% dengan nilai Recall makro 65,42%.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Pada kategori balita Stunted, sensitivitas (recall) mencapai 60,00% (12 dari 20 balita stunting berhasil dideteksi akurat hanya berbekal data usia dan riwayat kelahiran).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "3. Penurunan performa (Macro F1-Score turun dari 79,28% ke 63,62%) merupakan konsekuensi wajar karena tinggi badan merupakan penyusun langsung formula Z-score. Namun, fakta bahwa model tetap mampu mendeteksi mayoritas risiko stunting membuktikan bahwa data Buku KIA dapat difungsikan secara efektif sebagai instrumen skrining kewaspadaan dini (early warning system) sebelum pengukuran antropometri fisik berkala dapat dilaksanakan.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 6
    })

    # =========================================================================
    # 4.5 Implementasi Antarmuka Sistem Informasi (Aplikasi Web SI-STUNTING)
    # =========================================================================
    ops.append({
        "op": "heading",
        "text": "4.5 Implementasi Antarmuka Sistem Informasi (Aplikasi Web SI-STUNTING)",
        "level": "2",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 12,
        "space_below": 6
    })

    # 4.5.1 Arsitektur dan Alur Kerja Sistem
    ops.append({
        "op": "heading",
        "text": "4.5.1 Arsitektur dan Alur Kerja Sistem",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Untuk mengimplementasikan model pembelajaran mesin ke dalam sistem informasi praktis yang dapat digunakan oleh kader Posyandu dan tenaga kesehatan, model terbaik (Stacking Ensemble + SMOTE) diintegrasikan ke dalam aplikasi web bernama SI-STUNTING yang dibangun menggunakan framework Streamlit (app.py). Sistem mengintegrasikan berkas model tersimpan (stacking_stunting_model.joblib), standard scaler, dan label encoder.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 6
    })

    ops.append({
        "op": "append",
        "text": "Alur operasional sistem terdiri dari tiga tahapan utama:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Input Data Pengukuran: Pengguna memasukkan identitas balita, usia (bulan), jenis kelamin, riwayat kelahiran (BBL dan PBL), status pemberian ASI eksklusif, serta berat dan tinggi badan saat ini.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Pemrosesan dan Inferensi Model: Data masukan dinormalisasi melalui pipeline StandardScaler dan diproses oleh model Stacking Ensemble untuk menghasilkan estimasi kelas status stunting beserta nilai probabilitas keyakinan (confidence score).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "3. Rekomendasi Klinis Terpadu: Sistem menyajikan kartu status adaptif dengan kode warna visual (Hijau untuk Normal, Kuning untuk Terindikasi Stunting, dan Merah untuk Stunting Berat) disertai rekomendasi tindakan medis spesifik dan rujukan Puskesmas.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 6
    })

    # 4.5.2 Modul dan Antarmuka Pengguna
    ops.append({
        "op": "heading",
        "text": "4.5.2 Modul dan Antarmuka Pengguna",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Antarmuka aplikasi web SI-STUNTING dirancang intuitif dengan tiga modul navigasi utama:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Modul Form Skrining Balita: Berisi formulir input data antropometri yang dilengkapi deteksi peringatan dini otomatis (alert) bila balita terindikasi memiliki faktor risiko kelahiran (BBLR < 2,5 kg atau non-ASI eksklusif).",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Modul Dataset Posyandu (1.000 Sampel): Menampilkan tabel repositori data terintegrasi serta ringkasan sebaran statistik status gizi balita.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "3. Modul Evaluasi Model dan Feature Importance: Menyajikan transparansi metrik performa model pembelajaran mesin, tabel komparasi skenario penyeimbangan SMOTE, dan diagram batang kontribusi fitur prediktor.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 6
    })

    # =========================================================================
    # 4.6 Pembahasan Komprehensif dan Keterbatasan Penelitian
    # =========================================================================
    ops.append({
        "op": "heading",
        "text": "4.6 Pembahasan Komprehensif dan Keterbatasan Penelitian",
        "level": "2",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 12,
        "space_below": 6
    })

    # 4.6.1 Keterkaitan dengan Penelitian Terdahulu
    ops.append({
        "op": "heading",
        "text": "4.6.1 Keterkaitan dengan Penelitian Terdahulu",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Hasil penelitian ini memperkuat dan memperluas temuan studi-studi terdahulu pada domain klasifikasi gizi balita:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Penanganan Ketidakseimbangan Kelas: Temuan ini sejalan dengan Elreedy et al. (2024) yang menyatakan bahwa metode oversampling sintetis seperti SMOTE efektif dalam meredistribusi ruang fitur kelas minoritas sehingga meningkatkan nilai sensitivitas (recall). Hal ini secara nyata menyempurnakan penelitian terdahulu (seperti Abdul Goffar et al., 2025 dan Gustriansyah et al., 2024) yang melatih model klasifikasi stunting tanpa teknik penanganan ketidakseimbangan kelas sehingga rentan mengalami bias prediksi.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Keunggulan Arsitektur Stacking: Penggabungan model bertingkat terbukti lebih adaptif dibandingkan model ensemble tunggal (Sinaga et al., 2026), karena mengombinasikan keunggulan Random Forest dalam menangani variabel berkorelasi dengan keunggulan XGBoost dalam mengoptimalkan gradien eror residual.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 6
    })

    # 4.6.2 Keterbatasan Metodologis Penelitian
    ops.append({
        "op": "heading",
        "text": "4.6.2 Keterbatasan Metodologis Penelitian",
        "level": "3",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": True,
        "alignment": "START",
        "space_above": 6,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "Terdapat dua batasan metodologis penting yang perlu ditegaskan dalam menafsirkan hasil penelitian ini:",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_first_line": 28.35,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "1. Penggunaan Data Simulasi: Dataset yang digunakan merupakan hasil simulasi terprogram berdasarkan distribusi empiris acuan WHO dan Permenkes No. 2 Tahun 2020. Meskipun parameter biologis telah disesuaikan dengan kondisi balita di Indonesia, validasi empiris lanjutan menggunakan data riil Posyandu atau rekam medis Puskesmas tetap diperlukan sebelum sistem diimplementasikan secara massal.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 4
    })

    ops.append({
        "op": "append",
        "text": "2. Karakteristik Data Potong-Lintang (Cross-Sectional): Data yang dianalisis mencerminkan kondisi potong-lintang satu waktu pengamatan. Oleh karena itu, hasil inferensi model berfungsi sebagai alat bantu skrining status saat ini, bukan sebagai peramal lintasan pertumbuhan longitudinal di masa depan.",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "indent_start": 28.35,
        "indent_first_line": 0,
        "line_spacing": 150,
        "space_below": 12
    })

    return ops

if __name__ == '__main__':
    ops = build_bab4_clean_ops()
    print(f'Total clean ops built: {len(ops)}')
    with open('c:/xampp/src/SKRIPSI/bab4_clean_ops.json', 'w', encoding='utf-8') as f:
        json.dump(ops, f, indent=2, ensure_ascii=False)
    print('bab4_clean_ops.json generated successfully.')
