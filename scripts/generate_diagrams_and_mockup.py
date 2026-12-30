"""
Generate high-resolution academic diagrams for Skripsi:
1. gambar/crisp_dm_stunting.png (CRISP-DM Research Methodology Flowchart)
2. gambar/uml_usecase_sistunting.png (UML Use Case Diagram for SI-STUNTING)
3. gambar/mockup_antarmuka_sistunting.png (UI Mockup of SI-STUNTING Streamlit App)
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse

OUT_DIR = r"c:\xampp\src\SKRIPSI\gambar"
os.makedirs(OUT_DIR, exist_ok=True)


def draw_crisp_dm():
    fig, ax = plt.subplots(figsize=(11, 13.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis("off")

    ax.text(5, 13.55, "ALUR METODOLOGI PENELITIAN BERBASIS CRISP-DM",
            ha="center", va="center", fontsize=14, fontweight="bold", color="#1A365D", family="DejaVu Sans")
    ax.text(5, 13.15, "Klasifikasi Status Gizi & Deteksi Dini Stunting Balita (Stacking Ensemble + SMOTE-NC)",
            ha="center", va="center", fontsize=10, color="#4A5568", family="DejaVu Sans")

    stages = [
        ("1. Business Understanding",
         "• Identifikasi kendala skrining manual di Posyandu & fenomena accuracy paradox.\n"
         "• Perumusan 3 tujuan penelitian & standar acuan WHO 2006 / Permenkes No. 2/2020.",
         "#EBF8FF", "#2B6CB0"),
        ("2. Data Understanding",
         "• Akuisisi dataset simulasi representatif 1.000 sampel balita (usia 1–59 bulan).\n"
         "• Analisis 7 fitur prediktor (antropometri & riwayat lahir) + 3 target (TB/U, BB/TB, BB/U).\n"
         "• Identifikasi ketimpangan kelas (rasio 4,4 : 1 pada TB/U) & penggabungan kelas langka.",
         "#E6FFFA", "#2C7A7B"),
        ("3. Data Preparation",
         "• Stratified Train-Test Split 80:20 (800 data latih, 200 data uji terisolasi).\n"
         "• Label Encoding fitur kategorik & StandardScaler (fit murni pada data latih).\n"
         "• Penyeimbangan SMOTE-NC (k = 5) dienkapsulasi di dalam pipeline Stratified 5-Fold CV.",
         "#FEFCBF", "#B7791F"),
        ("4. Modeling",
         "• Pelatihan Skenario A (Tanpa SMOTE) vs Skenario B (SMOTE-NC) pada 3 indeks (18 eksperimen).\n"
         "• Base Learners: Random Forest (Bagging) & XGBoost (Boosting) + tuning GridSearchCV.\n"
         "• Meta-Learner: Logistic Regression pada arsitektur Stacking Ensemble.",
         "#FAF5FF", "#6B46C1"),
        ("5. Evaluation",
         "• Validasi Silang (Mean ± SD) & Uji Independen: Confusion Matrix, Macro P/R/F1, ROC-AUC.\n"
         "• Permutation Feature Importance (10 repetisi), Uji Ablasi (4 fitur), & Uji Statistik McNemar.",
         "#FFF5F5", "#C53030"),
        ("6. Deployment",
         "• Integrasi model terlatih ke prototipe web interaktif Streamlit (SI-STUNTING).\n"
         "• Dukungan prediksi 3 indeks sekaligus, Mode Uji Ablasi Buku KIA, & pengujian Black-Box.",
         "#F0FFF4", "#2F855A"),
    ]

    box_w = 8.4
    box_h = 1.65
    x0 = (10 - box_w) / 2
    y_positions = [11.0, 8.95, 6.9, 4.85, 2.8, 0.75]

    for idx, ((title, desc, bg, border), y0) in enumerate(zip(stages, y_positions)):
        rect = FancyBboxPatch((x0, y0), box_w, box_h,
                              boxstyle="round,pad=0.08,rounding_size=0.15",
                              facecolor=bg, edgecolor=border, linewidth=2.0)
        ax.add_patch(rect)

        # Header band
        hdr_h = 0.42
        hdr = FancyBboxPatch((x0, y0 + box_h - hdr_h), box_w, hdr_h,
                             boxstyle="round,pad=0.08,rounding_size=0.12",
                             facecolor=border, edgecolor=border, linewidth=1.0)
        ax.add_patch(hdr)
        ax.text(x0 + 0.25, y0 + box_h - hdr_h / 2, title,
                ha="left", va="center", fontsize=11, fontweight="bold", color="white")

        ax.text(x0 + 0.25, y0 + (box_h - hdr_h) / 2, desc,
                ha="left", va="center", fontsize=9.2, color="#1A202C", linespacing=1.4)

        if idx < len(stages) - 1:
            ax.annotate("", xy=(5, y_positions[idx + 1] + box_h + 0.08), xytext=(5, y0 - 0.08),
                        arrowprops=dict(arrowstyle="-|>", lw=2.2, color="#4A5568"))

    # Feedback arrow from Evaluation back to Business/Data Prep
    ax.annotate("", xy=(0.45, 11.8), xytext=(0.45, 3.6),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, linestyle="--", color="#718096"))
    ax.plot([0.45, x0 - 0.08], [3.6, 3.6], linestyle="--", lw=1.8, color="#718096")
    ax.plot([0.45, x0 - 0.08], [11.8, 11.8], linestyle="--", lw=1.8, color="#718096")
    ax.text(0.25, 7.7, "Iterasi & Perbaikan Pipeline", rotation=90,
            ha="center", va="center", fontsize=9, color="#4A5568", fontweight="bold")

    out_path = os.path.join(OUT_DIR, "crisp_dm_stunting.png")
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()
    print("Saved:", out_path)


def draw_uml_usecase():
    fig, ax = plt.subplots(figsize=(12, 8.5), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8.5)
    ax.axis("off")

    ax.text(6, 8.15, "UML USE CASE DIAGRAM — SISTEM INFORMASI SI-STUNTING",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#1A365D")

    # System Boundary
    sys_box = patches.Rectangle((2.7, 0.5), 6.6, 7.2, linewidth=2, edgecolor="#2B6CB0",
                                facecolor="#F7FAFC", linestyle="-")
    ax.add_patch(sys_box)
    ax.text(6, 7.42, "Sistem Informasi Skrining Stunting Balita (SI-STUNTING)",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#2B6CB0")

    def draw_actor(x, y, label):
        # Head
        head = Circle((x, y + 0.55), 0.22, facecolor="white", edgecolor="#1A202C", lw=1.8)
        ax.add_patch(head)
        # Body
        ax.plot([x, x], [y + 0.33, y - 0.25], color="#1A202C", lw=1.8)
        # Arms
        ax.plot([x - 0.35, x + 0.35], [y + 0.15, y + 0.15], color="#1A202C", lw=1.8)
        # Legs
        ax.plot([x, x - 0.28], [y - 0.25, y - 0.7], color="#1A202C", lw=1.8)
        ax.plot([x, x + 0.28], [y - 0.25, y - 0.7], color="#1A202C", lw=1.8)
        ax.text(x, y - 1.0, label, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#1A202C")

    draw_actor(1.2, 4.3, "Kader Posyandu /\nTenaga Kesehatan")
    draw_actor(10.8, 4.3, "Peneliti /\nDosen Penguji")

    use_cases = [
        (6.0, 6.6, "UC-01: Memilih Mode Skrining\n(Komprehensif 3 Indeks / Dini Buku KIA)", "#EBF8FF"),
        (6.0, 5.6, "UC-02: Memasukkan Data Antropometri\n& Riwayat Kelahiran Balita", "#EBF8FF"),
        (6.0, 4.6, "UC-03: Menjalankan Inferensi\nModel Stacking Ensemble", "#E6FFFA"),
        (6.0, 3.6, "UC-04: Melihat Status Gizi, Probabilitas\n& Rekomendasi Tindak Lanjut", "#E6FFFA"),
        (6.0, 2.5, "UC-05: Mengeksplorasi Dataset\nSimulasi Representatif (1.000 Sampel)", "#FAF5FF"),
        (6.0, 1.5, "UC-06: Melihat Evaluasi 18 Eksperimen,\nConfusion Matrix & Feature Importance", "#FAF5FF"),
        (6.0, 0.85, "UC-07: Membaca Panduan Klinis\nWHO 2006 & Permenkes No. 2/2020", "#FEFCBF"),
    ]

    uc_w, uc_h = 4.9, 0.72
    for cx, cy, label, bg in use_cases:
        h = 0.56 if "UC-07" in label else uc_h
        ell = Ellipse((cx, cy), width=uc_w, height=h, facecolor=bg, edgecolor="#2B6CB0", lw=1.5)
        ax.add_patch(ell)
        ax.text(cx, cy, label, ha="center", va="center", fontsize=8.4, color="#1A202C", fontweight="medium")

    # Associations Kader Posyandu -> UC 01..04, UC 07
    for cy in [6.6, 5.6, 4.6, 3.6, 0.85]:
        ax.plot([1.6, 3.55], [4.4, cy], color="#2D3748", lw=1.2)

    # Associations Peneliti / Penguji -> UC 01..07
    for cy in [6.6, 5.6, 4.6, 3.6, 2.5, 1.5, 0.85]:
        ax.plot([10.4, 8.45], [4.4, cy], color="#4A5568", lw=1.2, linestyle="-")

    out_path = os.path.join(OUT_DIR, "uml_usecase_sistunting.png")
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()
    print("Saved:", out_path)


def draw_mockup():
    fig, ax = plt.subplots(figsize=(13, 8.2), dpi=300)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 8.2)
    ax.axis("off")

    # Browser window frame
    win = FancyBboxPatch((0.2, 0.2), 12.6, 7.8, boxstyle="round,pad=0.05,rounding_size=0.15",
                         facecolor="#FFFFFF", edgecolor="#CBD5E0", lw=2)
    ax.add_patch(win)

    # Top browser bar
    top_bar = patches.Rectangle((0.2, 7.45), 12.6, 0.55, facecolor="#EDF2F7", edgecolor="#CBD5E0", lw=1)
    ax.add_patch(top_bar)
    for idx, col in enumerate(["#FC8181", "#F6E05E", "#68D391"]):
        ax.add_patch(Circle((0.55 + idx * 0.28, 7.72), 0.09, facecolor=col, edgecolor="none"))
    url_box = FancyBboxPatch((1.6, 7.56), 8.5, 0.32, boxstyle="round,pad=0.02,rounding_size=0.08",
                             facecolor="white", edgecolor="#CBD5E0", lw=1)
    ax.add_patch(url_box)
    ax.text(1.8, 7.72, "http://localhost:8501 — SI-STUNTING (Prototipe Aplikasi Web Streamlit)",
            ha="left", va="center", fontsize=8.5, color="#4A5568")

    # Sidebar
    sidebar = patches.Rectangle((0.2, 0.2), 2.8, 7.25, facecolor="#F7FAFC", edgecolor="#E2E8F0", lw=1)
    ax.add_patch(sidebar)
    ax.text(1.6, 7.05, "Informasi Sistem", ha="center", va="center", fontsize=10.5, fontweight="bold", color="#1A365D")
    sb_txt = (
        "• Arsitektur: Stacking\n"
        "• Base: RF + XGBoost\n"
        "• Meta: Logistic Reg.\n"
        "• Penyeimbang: SMOTE-NC\n"
        "• Indeks: TB/U, BB/TB, BB/U\n"
        "• Acuan: WHO 2006 &\n"
        "  Permenkes No. 2/2020\n\n"
        "[Pemberitahuan Medis]\n"
        "Prototipe akademik (PoC)\n"
        "sebagai alat bantu\n"
        "penapisan awal, bukan\n"
        "pengganti diagnosis dokter."
    )
    ax.text(0.4, 5.1, sb_txt, ha="left", va="center", fontsize=8, color="#2D3748", linespacing=1.45)

    # Main Content Header
    ax.text(3.35, 7.05, "SI-STUNTING : Sistem Deteksi Dini Stunting Balita",
            ha="left", va="center", fontsize=13, fontweight="bold", color="#1A365D")
    ax.text(3.35, 6.72, "Prototipe Skrining Status Gizi Berbasis Stacking Ensemble (RF + XGBoost) + SMOTE-NC",
            ha="left", va="center", fontsize=8.8, color="#4A5568")

    # Tabs
    tabs = ["Form Skrining (Multi-Indeks)", "Dataset (1.000 Sampel)", "Evaluasi Bab 4", "Panduan Klinis"]
    tx = 3.35
    for i, t in enumerate(tabs):
        tw = 2.25 if i < 2 else 1.85
        bg = "#2B6CB0" if i == 0 else "#EDF2F7"
        fg = "white" if i == 0 else "#4A5568"
        tb = FancyBboxPatch((tx, 6.18), tw, 0.34, boxstyle="round,pad=0.02,rounding_size=0.06",
                            facecolor=bg, edgecolor="#CBD5E0", lw=1)
        ax.add_patch(tb)
        ax.text(tx + tw / 2, 6.35, t, ha="center", va="center", fontsize=7.6, fontweight="bold", color=fg)
        tx += tw + 0.12

    # Radio Mode Selector
    rad = FancyBboxPatch((3.35, 5.52), 9.1, 0.50, boxstyle="round,pad=0.03,rounding_size=0.08",
                         facecolor="#EBF8FF", edgecolor="#90CDF4", lw=1)
    ax.add_patch(rad)
    ax.text(3.5, 5.84, "(•) Mode 1: Skrining Komprehensif (3 Indeks: TB/U, BB/TB, BB/U — 7 Fitur Lengkap)",
            ha="left", va="center", fontsize=8.0, fontweight="bold", color="#2B6CB0")
    ax.text(3.5, 5.63, "( ) Mode 2: Skrining Dini Buku KIA (Uji Ablasi: Umur & Riwayat Perinatal Saja)",
            ha="left", va="center", fontsize=8.0, color="#4A5568")

    # Form Input Panel (2 Columns)
    f_left = FancyBboxPatch((3.35, 3.35), 4.4, 2.0, boxstyle="round,pad=0.03,rounding_size=0.08",
                            facecolor="#FFFFFF", edgecolor="#CBD5E0", lw=1)
    ax.add_patch(f_left)
    ax.text(3.5, 5.15, "Identitas & Riwayat Kelahiran (Buku KIA)", ha="left", va="center", fontsize=8.5, fontweight="bold", color="#1A365D")
    ax.text(3.5, 4.25, "ID Balita     : [ Ananda Rizky (BLT-1001) ]\nJenis Kelamin : [ Laki-laki v ]  Usia : [ 24 bln ]\nASI Eksklusif : [ Ya v ]\nBerat Lahir   : [ 2.4 kg ]  Panjang Lahir: [ 46.5 cm ]",
            ha="left", va="center", fontsize=7.8, color="#2D3748", linespacing=1.55, family="monospace")

    f_right = FancyBboxPatch((8.0, 3.35), 4.45, 2.0, boxstyle="round,pad=0.03,rounding_size=0.08",
                             facecolor="#FFFFFF", edgecolor="#CBD5E0", lw=1)
    ax.add_patch(f_right)
    ax.text(8.15, 5.15, "Pengukuran Antropometri Terkini Posyandu", ha="left", va="center", fontsize=8.5, fontweight="bold", color="#1A365D")
    ax.text(8.15, 4.35, "Berat Badan Terkini  : [ 9.2 kg ]\nTinggi Badan Terkini : [ 77.5 cm ]\nTanggal Pemeriksaan  : [ 2026-12-05 ]\nKetentuan: <24 bln terlentang; >=24 bln berdiri",
            ha="left", va="center", fontsize=7.8, color="#2D3748", linespacing=1.55, family="monospace")

    # Submit Button
    btn = FancyBboxPatch((3.35, 2.82), 9.1, 0.36, boxstyle="round,pad=0.02,rounding_size=0.08",
                         facecolor="#C53030", edgecolor="none")
    ax.add_patch(btn)
    ax.text(7.9, 3.0, "Jalankan Inferensi Model Stacking Ensemble", ha="center", va="center",
            fontsize=9, fontweight="bold", color="white")

    # Output Cards (3 Indices)
    cards = [
        (3.35, "1. Indeks TB/U (Stunting)", "Stunted (70.6%)", "#FEFCBF", "#D69E2E",
         "• Normal: 6.5%\n• Severely Stunted: 22.9%\n• Stunted: 70.6%"),
        (6.45, "2. Indeks BB/TB (Wasting)", "Gizi Baik (95.1%)", "#F0FFF4", "#38A169",
         "• Gizi Baik: 95.1%\n• Gizi Kurang: 4.0%\n• Gizi Buruk: 0.3%"),
        (9.55, "3. Indeks BB/U (Underweight)", "BB Kurang (85.7%)", "#FEFCBF", "#D69E2E",
         "• BB Kurang: 85.7%\n• BB Normal: 14.0%\n• BB Sangat Kurang: 0.1%"),
    ]
    for cx, title, status, bg, brd, probs in cards:
        cbox = FancyBboxPatch((cx, 0.45), 2.9, 2.15, boxstyle="round,pad=0.03,rounding_size=0.08",
                              facecolor=bg, edgecolor=brd, lw=1.5)
        ax.add_patch(cbox)
        ax.text(cx + 0.12, 2.40, title, ha="left", va="center", fontsize=8.2, fontweight="bold", color="#1A202C")
        ax.text(cx + 0.12, 2.02, status, ha="left", va="center", fontsize=9.5, fontweight="bold", color=brd)
        ax.text(cx + 0.12, 1.15, probs, ha="left", va="center", fontsize=7.6, color="#2D3748", linespacing=1.5)

    out_path = os.path.join(OUT_DIR, "mockup_antarmuka_sistunting.png")
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()
    print("Saved:", out_path)


if __name__ == "__main__":
    draw_crisp_dm()
    draw_uml_usecase()
    draw_mockup()
    print("ALL DIAGRAMS & MOCKUP GENERATED SUCCESSFULLY!")
