# BAB II
TINJAUAN PUSTAKA

## 2.1 Konsep Gizi Balita dan Periode Golden Age
Kesehatan dan status gizi pada anak usia dini memegang peranan krusial dalam menentukan kualitas pertumbuhan biologis serta kapasitas intelektual manusia di masa mendatang. Rentang usia balita (0–59 bulan) diklasifikasikan sebagai periode *golden age*, yaitu jendela kritis di mana proses maturasi organogenesis, diferensiasi neuron otak, serta pertumbuhan linear fisik berlangsung dalam laju akselerasi tertinggi (Bhavnani et al. 2021). Gangguan pemenuhan mikronutrien dan makronutrien pada interval krusial 1.000 Hari Pertama Kehidupan (HPK)—yang terhitung sejak fase konsepsi intrauterin hingga anak berusia dua tahun—menimbulkan defisit metabolisme yang berpotensi menetap hingga dewasa. Kondisi malnutrisi kronis ini berkaitan dengan peningkatan kerentanan terhadap infeksi saluran napas dan pencernaan, perlambatan perkembangan kognitif, serta penurunan produktivitas kelak (Bitew et al. 2022; Mulyaningsih et al. 2021).

Manifestasi awal dari kegagalan proses tumbuh kembang umumnya bermula dari fenomena perlambatan kurva pertumbuhan (*growth faltering*), yang sering kali tidak disadari sebelum balita jatuh ke dalam kondisi patologis. Penelitian menunjukkan bahwa timbulnya *growth faltering* pada bayi berkaitan dengan faktor riwayat perinatal seperti Berat Badan Lahir Rendah (BBLR < 2.500 gram), panjang lahir rendah (< 48 cm), serta penghentian ASI eksklusif sebelum usia enam bulan (Hendy et al. 2025; Pratiwi et al. 2021). Oleh karena itu, evaluasi pertumbuhan anak memerlukan pemantauan terhadap faktor riwayat kelahiran dan pola asuh awal secara terpadu di samping pengukuran antropometri rutin.

## 2.2 Standar Antropometri Anak dan Klasifikasi Status Gizi
Antropometri gizi anak merupakan instrumen pengukuran dimensi kuantitatif non-invasif yang diadopsi secara luas untuk menilai status kecukupan nutrisi dan pola pertumbuhan skeletal anak. Organisasi Kesehatan Dunia (*World Health Organization* / WHO) menetapkan kurva *WHO Child Growth Standards* yang diturunkan melalui studi *Multicentre Growth Reference Study* (MGRS), mencakup sampel balita sehat dari enam negara representatif global (WHO 2006). Di Indonesia, acuan baku ini diadopsi secara resmi melalui Peraturan Menteri Kesehatan Republik Indonesia Nomor 2 Tahun 2020 tentang Standar Antropometri Anak (Kementerian Kesehatan Republik Indonesia 2020).

Penilaian status gizi klinis dilakukan melalui transformasi parameter hasil ukur mentah—mencakup umur (bulan), jenis kelamin, berat badan (kg), dan panjang/tinggi badan (cm)—ke dalam nilai deviasi baku standar yang disebut $Z\text{-score}$. Mengacu pada ketentuan Permenkes RI No. 2 Tahun 2020, nilai deviasi standar ($SD$) yang digunakan bersifat asimetris, yaitu dihitung berdasarkan selisih antara median ($M$) dengan nilai rujukan pada persentil deviasi yang bersesuaian:

$$Z\text{-score} = \begin{cases} 
\dfrac{X - M}{SD_{\text{atas}}}, & \text{jika } X \ge M \quad (\text{di mana } SD_{\text{atas}} = +1\,SD - M) \\[10pt]
\dfrac{X - M}{SD_{\text{bawah}}}, & \text{jika } X < M \quad (\text{di mana } SD_{\text{bawah}} = M - (-1\,SD))
\end{cases}$$

di mana $X$ merepresentasikan nilai pengukuran riil balita, dan $M$ adalah nilai median populasi rujukan standar pada kelompok umur dan jenis kelamin yang bersesuaian. Mengacu pada Permenkes RI No. 2 Tahun 2020, penilaian status pertumbuhan balita diklasifikasikan ke dalam tiga indeks utama:

1. **Indeks Tinggi Badan menurut Umur (TB/U) atau Panjang Badan menurut Umur (PB/U):**
   * *Sangat Pendek (Severely Stunted)*: $Z\text{-score} < -3{,}0\text{ SD}$
   * *Pendek (Stunted)*: $-3{,}0\text{ SD} \le Z\text{-score} < -2{,}0\text{ SD}$
   * *Normal*: $-2{,}0\text{ SD} \le Z\text{-score} \le +3{,}0\text{ SD}$
   * *Tinggi*: $Z\text{-score} > +3{,}0\text{ SD}$
2. **Indeks Berat Badan menurut Tinggi Badan (BB/TB) atau Berat Badan menurut Panjang Badan (BB/PB):**
   * *Gizi Buruk (Severely Wasted)*: $Z\text{-score} < -3{,}0\text{ SD}$
   * *Gizi Kurang (Wasted)*: $-3{,}0\text{ SD} \le Z\text{-score} < -2{,}0\text{ SD}$
   * *Gizi Baik (Normal)*: $-2{,}0\text{ SD} \le Z\text{-score} \le +1{,}0\text{ SD}$
   * *Berisiko Gizi Lebih*: $+1{,}0\text{ SD} < Z\text{-score} \le +2{,}0\text{ SD}$
   * *Gizi Lebih (Overweight)*: $+2{,}0\text{ SD} < Z\text{-score} \le +3{,}0\text{ SD}$
   * *Obesitas (Obese)*: $Z\text{-score} > +3{,}0\text{ SD}$
3. **Indeks Berat Badan menurut Umur (BB/U):**
   * *Berat Badan Sangat Kurang (Severely Underweight)*: $Z\text{-score} < -3{,}0\text{ SD}$
   * *Berat Badan Kurang (Underweight)*: $-3{,}0\text{ SD} \le Z\text{-score} < -2{,}0\text{ SD}$
   * *Berat Badan Normal*: $-2{,}0\text{ SD} \le Z\text{-score} \le +1{,}0\text{ SD}$
   * *Risiko Berat Badan Lebih*: $Z\text{-score} > +1{,}0\text{ SD}$

## 2.3 Penanganan Ketidakseimbangan Kelas Data dengan SMOTE dan SMOTE-NC
Salah satu tantangan umum dalam pemodelan klasifikasi data klinis adalah fenomena ketidakseimbangan distribusi kelas (*imbalanced class distribution*). Di lapangan, proporsi balita dengan status normal umumnya jauh lebih mendominasi dibandingkan kasus balita terindikasi *stunting*, gizi buruk, maupun gizi lebih (Ayele et al. 2025). Penggunaan algoritma klasifikasi standar pada kondisi data tidak seimbang rentan memicu *accuracy paradox*, yaitu situasi di mana model memperoleh akurasi keseluruhan yang tampak tinggi semata-mata karena memprediksi kelas mayoritas dengan tepat, sementara kemampuan mengenali sampel pada kelas minoritas (*Recall*) bernilai rendah (Mgomezulu et al. 2025).

Untuk membantu menyeimbangkan distribusi data latih, teknik *Synthetic Minority Oversampling Technique* (SMOTE) dapat diterapkan pada data klinis anak (Ayele et al. 2025; Mgomezulu et al. 2025). Pada dataset campuran yang memuat fitur numerik kontinu serta fitur kategorik biner (seperti jenis kelamin dan status ASI eksklusif bernilai 0 atau 1), varian SMOTE-NC (*Synthetic Minority Oversampling Technique for Nominal and Continuous*) digunakan. Pada fitur numerik, interpolasi jarak Euclidean digunakan untuk membangkitkan data sintetis, sedangkan pada fitur kategorik, nilai sintetis ditentukan berdasarkan modus (*most frequent category*) dari tetangga terdekat yang dievaluasi. Seluruh proses penyeimbangan kelas wajib dijalankan secara lokal di dalam lipatan data latih (*training fold*) pada skema validasi silang guna mencegah kebocoran data (*data leakage*) ke data validasi atau data uji (Mgomezulu et al. 2025).

## 2.4 Konsep Ensemble Learning
*Ensemble learning* adalah paradigma pemodelan prediktif komputasi di mana sejumlah model pembelajar dasar (*base learners*) digabungkan untuk menghasilkan keputusan klasifikasi dengan kapabilitas generalisasi yang lebih stabil dibandingkan penggunaan satu model tunggal. Dua pendekatan berbasis pohon keputusan yang banyak diterapkan adalah *bagging* dan *boosting*:

### 2.4.1 Random Forest (Bagging)
*Random Forest* merupakan algoritma *ensemble* berbasis *bootstrap aggregating* (*bagging*) yang membangun kumpulan pohon keputusan (*decision trees*) secara paralel dan independen (Gustriansyah et al. 2024). Setiap pohon dibentuk dari subset sampel data acak dengan pengembalian (*sampling with replacement*), serta mengevaluasi subset fitur acak pada tiap pemisahan simpul (*node split*). Variasi antarpohon tersebut membantu mereduksi varians model dan mengurangi kerentanan terhadap *overfitting* pada klasifikasi status gizi (Gustriansyah et al. 2024; Hendy et al. 2025). Keputusan klasifikasi akhir ditentukan melalui mekanisme pemungutan suara terbanyak (*majority voting*):

$$\hat{y} = \operatorname{argmax}_{c} \sum_{b=1}^{B} I(T_b(x) = c)$$

di mana $B$ adalah jumlah pohon (*n_estimators*), $T_b(x)$ adalah prediksi kelas dari pohon ke-$b$, dan $I(\cdot)$ merupakan fungsi indikator biner.

### 2.4.2 Extreme Gradient Boosting / XGBoost (Boosting)
Berbeda dengan pembentukan paralel pada *bagging*, *Extreme Gradient Boosting* (XGBoost) menerapkan pendekatan sekuensial *boosting*, di mana setiap pohon keputusan tambahan dibangun untuk meminimalkan residu galat dari pohon-pohon yang telah terbentuk sebelumnya (Abdul Goffar et al. 2025; Sinharoy et al. 2026). XGBoost mengoptimalkan fungsi tujuan (*objective function*) ter-regularisasi yang memuat fungsi kerugian turunan serta penalti terhadap kompleksitas struktur daun model:

$$\mathcal{L}^{(t)} = \sum_{i=1}^{n} l\left(y_i, \hat{y}_i^{(t-1)} + f_t(x_i)\right) + \Omega(f_t)$$

di mana $\Omega(f_t) = \gamma T + \frac{1}{2} \lambda \sum_{j=1}^{T} w_j^2$ merepresentasikan penalti regularisasi untuk mengontrol jumlah daun ($T$) dan bobot daun ($w_j$). Melalui pendekatan aproksimasi ekspansi Taylor orde kedua serta optimasi berbasis matriks gradien dan Hessian, XGBoost memiliki efisiensi komputasi yang tinggi dan kapabilitas yang kuat dalam memetakan interaksi non-linear pada data antropometri (Abdul Goffar et al. 2025; Sinaga et al. 2026).

### 2.4.3 Arsitektur Stacking Ensemble Learning
Metode *Stacking* (*Stacked Generalization*) memadukan beberapa model pembelajar dasar melalui model pembelajar tingkat kedua (*meta-learner*). Dalam konteks penelitian ini, *Stacking* memadukan dua pendekatan *ensemble* berbasis pohon yang berbeda mekanisme pembelajarannya, yaitu stabilitas reduksi varians dari *Random Forest* (*bagging*) dan koreksi residu terfokus dari *XGBoost* (*boosting*). Arsitektur pemodelan *Stacking* beroperasi dalam dua tingkatan:
1. **Tingkat 1 (*Base Learners*):** Model *Random Forest* dan *XGBoost* dilatih secara paralel pada ruang fitur masukan $X$. Melalui skema validasi silang internal $K\text{-Fold}$, masing-masing model menghasilkan estimasi probabilitas kelas (*class probability distribution*).
2. **Tingkat 2 (*Meta-Learner*):** Vektor probabilitas prediksi dari kedua model dasar disusun menjadi matriks fitur baru ($X_{\text{meta}}$). Selanjutnya, model pembelajar tingkat dua (*Logistic Regression*) dilatih di atas matriks probabilitas tersebut untuk menentukan kombinasi bobot keputusan terbaik dalam memprediksi kelas keluaran akhir.

## 2.5 Validasi Silang, Evaluasi Metrik, dan Permutation Feature Importance
Pengujian model klasifikasi dilakukan melalui dua tahapan, yaitu validasi silang (*Stratified 5-Fold Cross-Validation*) pada data latih serta pengujian independen pada data uji (*held-out test set*). Partisi berstrata menjaga proporsi rasio antarkelas target pada setiap lipatan (*fold*) tetap proporsional dengan distribusi populasi aslinya guna memitigasi bias sampling (Ndagijimana et al. 2023).

Performa inferensi model multi-kelas dengan jumlah kelas $C$ diukur melalui formulasi metrik formal:
1. **Accuracy (Multikelas):** Proporsi total instansi yang diklasifikasikan secara tepat dari total $N$ sampel data uji:
   $$\text{Accuracy} = \frac{1}{N} \sum_{c=1}^{C} TP_c$$
   di mana $TP_c$ adalah jumlah instansi kelas $c$ yang diprediksi secara benar.
2. **Macro-Averaged Precision:** Rata-rata tidak terbobot dari presisi pada masing-masing kelas $c$, yang memberikan bobot setara pada setiap kategori tanpa memandang dominasi ukuran kelas:
   $$\text{Precision}_{\text{macro}} = \frac{1}{C} \sum_{c=1}^{C} \frac{TP_c}{TP_c + FP_c}$$
3. **Macro-Averaged Recall:** Rata-rata tidak terbobot dari sensitivitas tiap kelas untuk mengukur kemampuan model menjaring seluruh kasus gangguan gizi pada setiap kelas minoritas:
   $$\text{Recall}_{\text{macro}} = \frac{1}{C} \sum_{c=1}^{C} \frac{TP_c}{TP_c + FN_c}$$
4. **Macro-Averaged F1-Score:** Rata-rata harmonik antara *Precision* dan *Recall* makro yang dievaluasi per kelas:
   $$\text{F1-Score}_{\text{macro}} = \frac{1}{C} \sum_{c=1}^{C} \frac{2 \times \text{Precision}_c \times \text{Recall}_c}{\text{Precision}_c + \text{Recall}_c}$$
5. **Multi-class ROC-AUC (One-vs-Rest):** Mengukur kemampuan separabilitas model dalam membedakan probabilitas kelas $c$ terhadap gabungan kelas lainnya secara makro rata-rata.

Untuk menganalisis kontribusi variabel prediktor pada model *Stacking Ensemble*, teknik *Permutation Feature Importance* diterapkan. Pada model pohon keputusan gabungan, *Permutation Feature Importance* mengevaluasi penurunan skor metrik (seperti *Macro F1-Score*) setelah nilai suatu fitur diacak secara acak pada data uji, sehingga mencerminkan ketergantungan nyata model terhadap variabel tersebut tanpa terpengaruh bias skala kontinu.

## 2.6 Kerangka Kerja CRISP-DM
*Cross-Industry Standard Process for Data Mining* (CRISP-DM) merupakan metodologi standar lintas industri yang menyediakan kerangka kerja terstruktur dan berulang (*iterative*) untuk proyek analitik data dan *machine learning*. Kerangka kerja CRISP-DM terdiri dari enam fase utama yang saling berkesinambungan:
1. ***Business Understanding*:** Memahami kebutuhan domain kesehatan masyarakat (skrining balita di Posyandu), kendala ketimpangan kelas (*accuracy paradox*), dan merumuskan tujuan teknis pemodelan.
2. ***Data Understanding*:** Mengumpulkan data awal, mendeskripsikan karakteristik statistik fitur, memverifikasi standar pelabelan antropometri, serta mengidentifikasi ketimpangan distribusi kelas target.
3. ***Data Preparation*:** Memilih fitur prediktor, membagi partisi data latih dan data uji secara berstrata, melakukan penyandian (*encoding*), standardisasi skala fitur, serta menyeimbangkan kelas minoritas menggunakan SMOTE-NC di dalam *pipeline* agar terhindar dari kebocoran data (*data leakage*).
4. ***Modeling*:** Memilih algoritma (*Random Forest*, *XGBoost*, dan *Stacking Ensemble*), menyetel *hyperparameter* melalui *GridSearchCV*, dan melatih model secara komparatif.
5. ***Evaluation*:** Menilai performa model secara menyeluruh menggunakan metrik multikelas, uji signifikansi statistik *McNemar*, *Permutation Feature Importance*, dan eksperimen ablasi fitur sebelum diputuskan layak diimplementasikan.
6. ***Deployment*:** Mengintegrasikan model terlatih ke dalam prototipe perangkat lunak interaktif berbasis web (*Streamlit*) agar dapat dioperasikan oleh pengguna akhir.

## 2.7 Uji Signifikansi Statistik McNemar
Uji *McNemar* merupakan uji statistik non-parametrik untuk membandingkan dua model klasifikasi berpasangan (*paired nominal data*) yang diuji pada himpunan data uji yang sama (McNemar, 1947). Uji ini mengevaluasi apakah perbedaan proporsi kesalahan prediksi antara dua model bersifat signifikan secara statistik atau hanya terjadi karena variasi kebetulan pada sampel uji.

Hasil prediksi benar dan salah dari Model 1 dan Model 2 dipetakan ke dalam tabel kontingensi $2 \times 2$ dengan empat sel: $a$ (keduanya benar), $b$ (Model 1 benar, Model 2 salah), $c$ (Model 1 salah, Model 2 benar), dan $d$ (keduanya salah). Statistik uji *McNemar* dengan koreksi kontinuitas Edwards dihitung pada derajat bebas $\text{df} = 1$:

$$\chi^2 = \frac{(|b - c| - 1)^2}{b + c}$$

Apabila jumlah pasangan diskordan ($b + c$) kecil, uji eksak binomial (*exact McNemar test*) digunakan sebagai pelengkap. Dengan taraf signifikansi $\alpha = 0,05$, jika nilai $p < 0,05$, maka hipotesis nol ($H_0$: kedua model memiliki tingkat kesalahan yang sama) ditolak, yang berarti terdapat perbedaan performa yang signifikan secara statistik antara kedua model.

## 2.8 Telaah Penelitian Terdahulu
Kajian terhadap literatur empiris menunjukkan beragam pendekatan dalam analisis status gizi dan stunting balita. Abdul Goffar et al. (2025) mengevaluasi model *machine learning* untuk prediksi stunting pada data antropometri balita dan mengimplementasikannya ke dalam aplikasi mobile, namun belum mengkaji teknik penanganan ketidakseimbangan kelas. Sinaga et al. (2026) membandingkan beberapa model *ensemble* dengan data antropometri rutin pada layanan primer, namun model diuji secara terpisah tanpa penggabungan ensemble bertingkat (*stacking*). Gustriansyah et al. (2024) meneliti penerapan *Random Forest* untuk klasifikasi status gizi multikelas balita dengan ukuran sampel 200 data, namun belum mengkaji penanganan distribusi data timpang dan atribut riwayat perinatal.

Pada konteks internasional, Ayele et al. (2025) dan Mgomezulu et al. (2025) menunjukkan bahwa penerapan SMOTE membantu meningkatkan skor *Recall* pada deteksi malnutrisi anak pada data survei berskala besar. Bitew et al. (2022) mengevaluasi performa algoritma *machine learning* berbasis pohon gradien untuk memprediksi indikator malnutrisi balita pada survei demografi kesehatan. Mengacu pada telaah tersebut, penelitian ini mengkaji penerapan metode *Stacking Ensemble* yang memadukan *Random Forest* dan *XGBoost* dengan penanganan SMOTE-NC di dalam *pipeline* validasi silang pada data latih, serta membandingkan performanya secara komparatif dengan dan tanpa SMOTE.
