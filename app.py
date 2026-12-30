"""
SISTEM INFORMASI SKRINING & DETEKSI DINI RISIKO STUNTING BALITA (SI-STUNTING)
Academic Research Prototype | Universitas Gunadarma
Fakultas Ilmu Komputer dan Teknologi Informasi — Program Studi Sistem Informasi
Metode: Stacking Ensemble Learning (Random Forest + XGBoost) Berbasis SMOTE-NC
Standar Acuan: Permenkes RI No. 2 Tahun 2020 & WHO Child Growth Standards 2006
"""
import json
import os
import subprocess
from datetime import date

import joblib
import numpy as np
import pandas as pd
import streamlit as st

try:
    import plotly.express as px
    import plotly.graph_objects as go
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

# ==============================================================================
# 1. KONFIGURASI HALAMAN & DESIGN SYSTEM CSS
# ==============================================================================
st.set_page_config(
    page_title="SI-STUNTING | Sistem Deteksi Dini Risiko Stunting Balita",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Red+Hat+Mono:wght@500;600&display=swap');

:root {
    --primary: #0F766E;
    --primary-soft: #CCFBF1;
    --secondary: #1D4ED8;
    --secondary-soft: #DBEAFE;
    --bg-main: #F4F7FB;
    --card-bg: #FFFFFF;
    --border-color: #E2E8F0;
    --text-primary: #172B4D;
    --text-secondary: #64748B;
    --normal: #16A34A;
    --normal-soft: #DCFCE7;
    --warning: #D97706;
    --warning-soft: #FEF3C7;
    --danger: #DC2626;
    --danger-soft: #FEE2E2;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    color: var(--text-primary);
}

.stApp {
    background-color: var(--bg-main);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    max-width: 1220px;
}

/* Header Identitas */
.top-header-card {
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 18px 24px;
    margin-bottom: 18px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
}
.top-header-title {
    font-size: 1.25rem;
    font-weight: 800;
    color: var(--text-primary);
    margin: 0;
    letter-spacing: -0.02em;
}
.top-header-sub {
    font-size: 0.85rem;
    color: var(--text-secondary);
    margin: 4px 0 0 0;
}
.badge-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.pill-badge {
    display: inline-flex;
    align-items: center;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
}
.pill-primary { background: var(--primary-soft); color: #115E59; }
.pill-secondary { background: var(--secondary-soft); color: #1E40AF; }
.pill-normal { background: var(--normal-soft); color: #166534; }
.pill-warning { background: var(--warning-soft); color: #92400E; }
.pill-danger { background: var(--danger-soft); color: #991B1B; }

/* Hero & Section Cards */
.hero-card {
    background: linear-gradient(135deg, #FFFFFF 0%, #F8FAFC 100%);
    border: 1px solid var(--border-color);
    border-left: 5px solid var(--primary);
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 18px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
}
.hero-title {
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0 0 6px 0;
}
.hero-desc {
    font-size: 0.92rem;
    color: var(--text-secondary);
    margin: 0;
    line-height: 1.5;
}

/* KPI & Clinical Cards */
.ui-card {
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    height: 100%;
}
.kpi-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.03em;
}
.kpi-value {
    font-family: 'Red Hat Mono', monospace;
    font-size: 1.65rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 4px 0;
}
.kpi-sub {
    font-size: 0.8rem;
    color: var(--text-secondary);
}

/* Mode Card */
.mode-card {
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 8px;
}
.mode-card-active {
    border: 2px solid var(--primary);
    background: #F0FDFA;
}

/* Probability Bar */
.prob-row {
    margin-bottom: 8px;
}
.prob-header {
    display: flex;
    justify-content: space-between;
    font-size: 0.82rem;
    margin-bottom: 3px;
}
.prob-track {
    width: 100%;
    height: 8px;
    background: #F1F5F9;
    border-radius: 999px;
    overflow: hidden;
}
.prob-fill {
    height: 100%;
    border-radius: 999px;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid var(--border-color);
}
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    padding-bottom: 12px;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 12px;
}
.sidebar-logo {
    width: 40px;
    height: 40px;
    border-radius: 10px;
    background: var(--primary);
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 1.1rem;
}
.sidebar-box {
    background: #F8FAFC;
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 0.82rem;
    color: var(--text-secondary);
    line-height: 1.5;
}
.mono-num {
    font-family: 'Red Hat Mono', monospace;
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ==============================================================================
# 2. PATH ARTEFAK & PEMUATAN MODEL (CACHED)
# ==============================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATASET_PATH = os.path.join(BASE_DIR, "data", "dataset_stunting_balita.csv")
EMPIRICAL_PATH = os.path.join(BASE_DIR, "empirical_results.json")
CV_SMOTE_PATH = os.path.join(BASE_DIR, "cek_cv_smote_results.json")


@st.cache_resource(show_spinner="Memuat model machine learning...")
def load_ml_artifacts():
    paths = {
        "model_tbu": os.path.join(MODELS_DIR, "model_tbu.joblib"),
        "model_bbtb": os.path.join(MODELS_DIR, "model_bbtb.joblib"),
        "model_bbu": os.path.join(MODELS_DIR, "model_bbu.joblib"),
        "model_abl": os.path.join(MODELS_DIR, "model_ablation_tbu.joblib"),
        "scaler_full": os.path.join(MODELS_DIR, "scaler_full.joblib"),
        "scaler_abl": os.path.join(MODELS_DIR, "scaler_ablation.joblib"),
        "encoders": os.path.join(MODELS_DIR, "encoders.joblib"),
    }
    if not all(os.path.exists(p) for p in paths.values()):
        train_script = os.path.join(BASE_DIR, "train_all_skripsi_models.py")
        if os.path.exists(train_script):
            subprocess.run(["python", train_script], check=True)
        else:
            return None
    return {k: joblib.load(p) for k, p in paths.items()}


@st.cache_data(show_spinner=False)
def load_dataset():
    if os.path.exists(DATASET_PATH):
        return pd.read_csv(DATASET_PATH)
    return None


@st.cache_data(show_spinner=False)
def load_json_file(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


artifacts = load_ml_artifacts()
if artifacts is None:
    st.error("Artefak model tidak ditemukan di folder `models/`. Pastikan file `.joblib` tersedia.")
    st.stop()

model_tbu = artifacts["model_tbu"]
model_bbtb = artifacts["model_bbtb"]
model_bbu = artifacts["model_bbu"]
model_abl = artifacts["model_abl"]
scaler_full = artifacts["scaler_full"]
scaler_abl = artifacts["scaler_abl"]
encoders = artifacts["encoders"]


# ==============================================================================
# 3. KOMPONEN UI REUSABLE
# ==============================================================================
def render_kpi_card(label: str, value: str, subtitle: str, accent_color: str = "#172B4D"):
    st.markdown(
        f"""
        <div class="ui-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value" style="color: {accent_color};">{value}</div>
            <div class="kpi-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def get_status_style(label: str):
    if label in ["Severely Stunted", "Gizi Buruk", "Berat Badan Sangat Kurang"]:
        return "pill-danger", "#DC2626", "🚨"
    if label in ["Stunted", "Gizi Kurang", "Berat Badan Kurang"]:
        return "pill-warning", "#D97706", "⚠️"
    if "Lebih" in label:
        return "pill-secondary", "#1D4ED8", "ℹ️"
    return "pill-normal", "#16A34A", "✅"


def render_clinical_card(title: str, subtitle: str, pred_label: str, caption: str, classes, probs):
    pill_cls, bar_color, icon = get_status_style(pred_label)
    max_prob = float(np.max(probs)) * 100

    prob_bars_html = ""
    for cls, pr in zip(classes, probs):
        pct = float(pr) * 100
        _, c_color, _ = get_status_style(cls)
        is_top = cls == pred_label
        weight = "700" if is_top else "400"
        prob_bars_html += f"""
        <div class="prob-row">
            <div class="prob-header">
                <span style="font-weight:{weight}; color:#172B4D;">{cls}</span>
                <span class="mono-num" style="font-weight:{weight}; color:#172B4D;">{pct:.1f}%</span>
            </div>
            <div class="prob-track">
                <div class="prob-fill" style="width:{pct:.1f}%; background:{c_color};"></div>
            </div>
        </div>
        """

    st.markdown(
        f"""
        <div class="ui-card">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px; margin-bottom:10px;">
                <div>
                    <div style="font-size:1.05rem; font-weight:700; color:#172B4D;">{title}</div>
                    <div style="font-size:0.8rem; color:#64748B;">{subtitle}</div>
                </div>
                <span class="pill-badge {pill_cls}">{icon} {pred_label}</span>
            </div>
            <div style="font-size:0.83rem; color:#475569; margin-bottom:12px;">{caption}</div>
            <div style="border-top:1px solid #E2E8F0; padding-top:10px;">
                <div style="display:flex; justify-content:space-between; font-size:0.8rem; color:#64748B; margin-bottom:8px;">
                    <span>Keyakinan Prediksi Model</span>
                    <span class="mono-num" style="font-weight:700; color:#172B4D;">{max_prob:.1f}%</span>
                </div>
                {prob_bars_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# 4. SESSION STATE INISIALISASI
# ==============================================================================
DEFAULT_FORM = {
    "nama_balita": "Ananda Rizky (BLT-1001)",
    "jk": "Laki-laki",
    "umur": 24,
    "asi": "Ya",
    "bb_lahir": 2.4,
    "pb_lahir": 46.5,
    "bb_sekarang": 9.2,
    "tb_sekarang": 77.5,
    "tgl_pemeriksaan": date.today(),
}

for k, v in DEFAULT_FORM.items():
    if k not in st.session_state:
        st.session_state[k] = v

if "mode_skrining" not in st.session_state:
    st.session_state["mode_skrining"] = "Mode 1"


def apply_quick_sample(sample_type: str):
    if sample_type == "normal":
        st.session_state.update({
            "nama_balita": "Balita Sampel Normal (BLT-N01)",
            "jk": "Laki-laki",
            "umur": 24,
            "asi": "Ya",
            "bb_lahir": 3.2,
            "pb_lahir": 50.0,
            "bb_sekarang": 12.2,
            "tb_sekarang": 87.5,
        })
    elif sample_type == "stunted":
        st.session_state.update({
            "nama_balita": "Balita Sampel Stunted (BLT-S02)",
            "jk": "Laki-laki",
            "umur": 24,
            "asi": "Tidak",
            "bb_lahir": 2.4,
            "pb_lahir": 46.5,
            "bb_sekarang": 10.2,
            "tb_sekarang": 79.5,
        })
    elif sample_type == "severely":
        st.session_state.update({
            "nama_balita": "Balita Sampel Severely Stunted (BLT-SS03)",
            "jk": "Perempuan",
            "umur": 18,
            "asi": "Tidak",
            "bb_lahir": 2.1,
            "pb_lahir": 45.0,
            "bb_sekarang": 7.6,
            "tb_sekarang": 70.5,
        })


def reset_form_state():
    st.session_state.update(DEFAULT_FORM)


# ==============================================================================
# 5. SIDEBAR & NAVIGASI UTAMA
# ==============================================================================
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-logo">SI</div>
            <div>
                <div style="font-weight:800; font-size:1.02rem; color:#172B4D;">SI-STUNTING</div>
                <div style="font-size:0.76rem; color:#64748B;">Universitas Gunadarma</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    menu = st.radio(
        "Navigasi Utama",
        [
            "🩺 Skrining Balita",
            "📊 Eksplorasi Dataset",
            "📈 Evaluasi Model",
            "📚 Panduan Klinis",
        ],
        label_visibility="collapsed",
    )

    st.markdown(
        """
        <div class="sidebar-box" style="margin-top: 12px;">
            <div style="font-weight:700; color:#172B4D; margin-bottom:6px;">Arsitektur Penelitian</div>
            • <b>Base Learner 1:</b> Random Forest<br>
            • <b>Base Learner 2:</b> XGBoost<br>
            • <b>Ensemble:</b> Stacking Ensemble<br>
            • <b>Meta-Learner:</b> Logistic Regression<br>
            • <b>Penyeimbang Kelas:</b> SMOTE-NC (k=5)<br>
            • <b>Indeks:</b> TB/U, BB/TB, BB/U
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-box" style="margin-top: 12px; border-left: 4px solid #0F766E;">
            <div style="font-weight:700; color:#0F766E; margin-bottom:4px;">● Academic Research Prototype</div>
            Aplikasi ini merupakan prototipe penelitian skripsi Sistem Informasi FIKTI Universitas Gunadarma.
            Luaran sistem berfungsi sebagai <b>alat bantu skrining awal</b>, bukan pengganti diagnosis resmi dokter atau tenaga kesehatan.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# 6. HEADER IDENTITAS APLIKASI
# ==============================================================================
st.markdown(
    """
    <div class="top-header-card">
        <div>
            <h1 class="top-header-title">SI-STUNTING — Sistem Deteksi Dini Risiko Stunting Balita</h1>
            <p class="top-header-sub">Academic Research Prototype | Fakultas Ilmu Komputer dan Teknologi Informasi · Program Studi Sistem Informasi · Universitas Gunadarma</p>
        </div>
        <div class="badge-row">
            <span class="pill-badge pill-secondary">Standar Antropometri WHO 2006</span>
            <span class="pill-badge pill-primary">Permenkes RI No. 2 Tahun 2020</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# HALAMAN 1: SKRINING BALITA
# ==============================================================================
if menu == "🩺 Skrining Balita":
    st.markdown(
        """
        <div class="hero-card">
            <h2 class="hero-title">Skrining Pertumbuhan Balita</h2>
            <p class="hero-desc">Masukkan data antropometri dan riwayat kelahiran balita untuk memperoleh hasil skrining awal multi-indeks berbasis Stacking Ensemble Learning (Random Forest + XGBoost) dan SMOTE-NC.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Pilihan Mode Visual Cards
    col_m1, col_m2 = st.columns(2)
    is_mode1 = st.session_state["mode_skrining"] == "Mode 1"
    with col_m1:
        cls_m1 = "mode-card mode-card-active" if is_mode1 else "mode-card"
        st.markdown(
            f"""
            <div class="{cls_m1}">
                <div style="font-weight:700; color:#172B4D;">Mode 1: Skrining Komprehensif (7 Fitur Lengkap)</div>
                <div style="font-size:0.82rem; color:#64748B; margin-top:4px;">Memprediksi 3 indeks sekaligus (TB/U, BB/TB, BB/U) menggunakan data antropometri terkini dan riwayat Buku KIA.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Pilih Mode Skrining Lengkap", use_container_width=True, type="primary" if is_mode1 else "secondary"):
            st.session_state["mode_skrining"] = "Mode 1"
            st.rerun()

    with col_m2:
        cls_m2 = "mode-card mode-card-active" if not is_mode1 else "mode-card"
        st.markdown(
            f"""
            <div class="{cls_m2}">
                <div style="font-weight:700; color:#172B4D;">Mode 2: Uji Ablasi Buku KIA (4 Fitur Dasar)</div>
                <div style="font-size:0.82rem; color:#64748B; margin-top:4px;">Deteksi dini risiko stunting hanya dari usia dan riwayat perinatal (tanpa pengukuran BB & TB terkini).</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Pilih Mode Uji Ablasi Buku KIA", use_container_width=True, type="primary" if not is_mode1 else "secondary"):
            st.session_state["mode_skrining"] = "Mode 2"
            st.rerun()

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # Quick Sample Buttons
    st.markdown("##### ⚡ Contoh Kasus Cepat (Quick Sample)")
    qs1, qs2, qs3, qs4 = st.columns([1, 1, 1.2, 0.8])
    with qs1:
        st.button("🟢 Contoh: Normal", on_click=apply_quick_sample, args=("normal",), use_container_width=True)
    with qs2:
        st.button("🟡 Contoh: Risiko Stunted", on_click=apply_quick_sample, args=("stunted",), use_container_width=True)
    with qs3:
        st.button("🔴 Contoh: Severely Stunted / BBLR", on_click=apply_quick_sample, args=("severely",), use_container_width=True)
    with qs4:
        st.button("🔄 Reset Form", on_click=reset_form_state, use_container_width=True)

    # Form Input
    with st.form("form_skrining"):
        c_id, c_ant, c_kia = st.columns(3)

        with c_id:
            st.markdown("##### A. Identitas & Karakteristik")
            nama_balita = st.text_input("Nama Balita / ID Registrasi", key="nama_balita")
            jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"], key="jk")
            umur = st.number_input("Usia Balita (bulan)", min_value=1, max_value=59, key="umur", help="Rentang valid balita: 1–59 bulan")
            tgl_pemeriksaan = st.date_input("Tanggal Pemeriksaan", key="tgl_pemeriksaan")

        with c_ant:
            st.markdown("##### B. Pengukuran Antropometri")
            if is_mode1:
                bb_sekarang = st.number_input("Berat Badan Saat Ini (kg)", min_value=2.0, max_value=30.0, step=0.1, key="bb_sekarang")
                tb_sekarang = st.number_input("Tinggi / Panjang Badan (cm)", min_value=40.0, max_value=125.0, step=0.5, key="tb_sekarang")
                st.caption("Ketentuan Permenkes 2/2020: < 24 bln diukur terlentang; ≥ 24 bln diukur berdiri.")
            else:
                bb_sekarang = None
                tb_sekarang = None
                st.warning("Mode Uji Ablasi aktif: Berat Badan & Tinggi Badan terkini dinonaktifkan untuk menguji prediksi berbasis Buku KIA (Bab 4.4).")

        with c_kia:
            st.markdown("##### C. Riwayat Kelahiran & Nutrisi")
            bb_lahir = st.number_input("Berat Badan Lahir / BBL (kg)", min_value=1.0, max_value=5.0, step=0.1, key="bb_lahir", help="Kriteria BBLR: < 2,5 kg")
            pb_lahir = st.number_input("Panjang Badan Lahir / PBL (cm)", min_value=35.0, max_value=55.0, step=0.5, key="pb_lahir", help="Standar normal lahir: 48–52 cm")
            asi = st.selectbox("Riwayat ASI Eksklusif (0–6 Bulan)", ["Ya", "Tidak"], key="asi")

        submit_btn = st.form_submit_button("🔍 Proses Skrining Stacking Ensemble", type="primary", use_container_width=True)

    # Eksekusi Inferensi
    if submit_btn:
        st.markdown("---")
        if is_mode1:
            st.markdown(f"### 📊 Hasil Skrining Komprehensif: {nama_balita}")
            st.caption("Catatan: Probabilitas model bersifat indikatif sebagai alat bantu skrining awal, bukan diagnosis medis pasti.")

            jk_enc = encoders["jenis_kelamin"].transform([jk])[0]
            asi_enc = encoders["asi_eksklusif"].transform([asi])[0]

            input_df = pd.DataFrame([{
                "jenis_kelamin": jk_enc,
                "umur_bulan": umur,
                "berat_lahir_kg": bb_lahir,
                "panjang_lahir_cm": pb_lahir,
                "asi_eksklusif": asi_enc,
                "berat_badan_kg": bb_sekarang,
                "tinggi_badan_cm": tb_sekarang,
            }])
            num_cols = ["umur_bulan", "berat_lahir_kg", "panjang_lahir_cm", "berat_badan_kg", "tinggi_badan_cm"]
            input_scaled = input_df.copy()
            input_scaled[num_cols] = scaler_full.transform(input_df[num_cols])
            X_input = input_scaled.values

            pred_tbu_label = encoders["target_tbu"].inverse_transform([model_tbu.predict(X_input)[0]])[0]
            probs_tbu = model_tbu.predict_proba(X_input)[0]

            pred_bbtb_label = encoders["target_bbtb"].inverse_transform([model_bbtb.predict(X_input)[0]])[0]
            probs_bbtb = model_bbtb.predict_proba(X_input)[0]

            pred_bbu_label = encoders["target_bbu"].inverse_transform([model_bbu.predict(X_input)[0]])[0]
            probs_bbu = model_bbu.predict_proba(X_input)[0]

            cap_tbu = {
                "Severely Stunted": "Kategori: Sangat Pendek (Z-score < -3 SD)",
                "Stunted": "Kategori: Pendek (-3 SD ≤ Z-score < -2 SD)",
                "Normal": "Kategori: Normal (-2 SD ≤ Z-score ≤ +3 SD)",
            }.get(pred_tbu_label, "Status TB/U")

            cap_bbtb = {
                "Gizi Buruk": "Status: Defisit Akut Berat (Z-score < -3 SD)",
                "Gizi Kurang": "Status: Kurang (-3 SD ≤ Z-score < -2 SD)",
                "Gizi Baik": "Status: Gizi Baik (-2 SD ≤ Z-score ≤ +1 SD)",
            }.get(pred_bbtb_label, "Status: Kelebihan Massa Tubuh (Z-score > +1 SD)" if "Lebih" in pred_bbtb_label else "Status BB/TB")

            cap_bbu = {
                "Berat Badan Sangat Kurang": "Kategori: Sangat Kurang (Z-score < -3 SD)",
                "Berat Badan Kurang": "Kategori: Kurang (-3 SD ≤ Z-score < -2 SD)",
                "Berat Badan Normal": "Kategori: Normal (-2 SD ≤ Z-score ≤ +1 SD)",
            }.get(pred_bbu_label, "Kategori: Risiko Lebih (Z-score > +1 SD)" if "Lebih" in pred_bbu_label else "Status BB/U")

            c1, c2, c3 = st.columns(3)
            with c1:
                render_clinical_card("1. Indeks TB/U", "Tinggi Badan menurut Umur (Stunting)", pred_tbu_label, cap_tbu, encoders["target_tbu"].classes_, probs_tbu)
            with c2:
                render_clinical_card("2. Indeks BB/TB", "Berat Badan menurut Tinggi (Wasting)", pred_bbtb_label, cap_bbtb, encoders["target_bbtb"].classes_, probs_bbtb)
            with c3:
                render_clinical_card("3. Indeks BB/U", "Berat Badan menurut Umur (Underweight)", pred_bbu_label, cap_bbu, encoders["target_bbu"].classes_, probs_bbu)

            st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
            rec1, rec2 = st.columns(2)
            with rec1:
                if (
                    pred_tbu_label in ["Severely Stunted", "Stunted"]
                    or pred_bbtb_label in ["Gizi Buruk", "Gizi Kurang"]
                    or pred_bbu_label in ["Berat Badan Sangat Kurang", "Berat Badan Kurang"]
                ):
                    st.warning(
                        "**A. Rekomendasi Tindak Lanjut Skrining**\n\n"
                        "• **Konsultasi Tenaga Kesehatan:** Bawa balita ke Puskesmas/Posyandu untuk evaluasi antropometri ulang.\n"
                        "• **Intervensi Nutrisi:** Optimalkan asupan protein hewani harian (telur, ikan, daging) dan MP-ASI bergizi seimbang.\n"
                        "• **Pemeriksaan Penyerta:** Cek riwayat infeksi berulang (diare/ISPA) yang dapat menghambat pertumbuhan."
                    )
                elif "Lebih" in pred_bbtb_label or "Lebih" in pred_bbu_label:
                    st.info(
                        "**A. Rekomendasi Tindak Lanjut Skrining**\n\n"
                        "• **Pemantauan Kelebihan Berat Badan:** Evaluasi pola makan tinggi gula/lemak dan aktivitas fisik bersama ahli gizi.\n"
                        "• **Pemantauan Rutin:** Lanjutkan penimbangan dan pengukuran bulanan di Posyandu."
                    )
                else:
                    st.success(
                        "**A. Rekomendasi Tindak Lanjut Skrining**\n\n"
                        "• **Pertumbuhan Optimal:** Indikasi pertumbuhan balita berada pada rentang ideal standar WHO.\n"
                        "• **Pemantauan Rutin:** Pertahankan pemantauan bulanan di Posyandu dan asupan gizi seimbang."
                    )
            with rec2:
                notes = []
                if bb_lahir < 2.5:
                    notes.append(f"• **Riwayat BBLR ({bb_lahir} kg):** Berkontribusi terhadap risiko perlambatan tumbuh linear.")
                if pb_lahir < 48.0:
                    notes.append(f"• **Panjang Lahir Rendah ({pb_lahir} cm):** Menunjukkan potensi perlambatan awal intrauterin.")
                if asi == "Tidak":
                    notes.append("• **Tidak ASI Eksklusif:** Berpotensi menurunkan perlindungan imunitas periode 0–6 bulan.")
                if not notes:
                    notes.append("• Riwayat awal kelahiran dan ASI eksklusif tercatat baik dan memenuhi standar ideal.")
                st.info("**B. Analisis Riwayat Determinan Awal**\n\n" + "\n".join(notes))

        else:
            st.markdown(f"### 📊 Hasil Skrining Dini Buku KIA (Uji Ablasi): {nama_balita}")
            asi_enc = encoders["asi_eksklusif"].transform([asi])[0]
            abl_df = pd.DataFrame([{
                "umur_bulan": umur,
                "berat_lahir_kg": bb_lahir,
                "panjang_lahir_cm": pb_lahir,
                "asi_eksklusif": asi_enc,
            }])
            abl_num_cols = ["umur_bulan", "berat_lahir_kg", "panjang_lahir_cm"]
            abl_scaled = abl_df.copy()
            abl_scaled[abl_num_cols] = scaler_abl.transform(abl_df[abl_num_cols])
            X_abl_input = abl_scaled.values

            pred_abl_label = encoders["target_tbu"].inverse_transform([model_abl.predict(X_abl_input)[0]])[0]
            probs_abl = model_abl.predict_proba(X_abl_input)[0]

            ca1, ca2 = st.columns([1.2, 1])
            with ca1:
                render_clinical_card(
                    "Proyeksi Risiko Stunting (Model Ablasi)",
                    "Berbasis Umur & Riwayat Kelahiran Buku KIA",
                    pred_abl_label,
                    "Digunakan sebagai penapis prioritas kunjungan Posyandu; tidak menggantikan pengukuran antropometri langsung.",
                    encoders["target_tbu"].classes_,
                    probs_abl,
                )
            with ca2:
                st.info(
                    "**Catatan Evaluasi Ilmiah Uji Ablasi (Bab 4.4)**\n\n"
                    "• Model ablasi hanya memanfaatkan umur, BBL, PBL, dan ASI eksklusif.\n"
                    "• Efektif untuk penapisan awal saat timbangan/stadiometer belum tersedia, namun tetap perlu konfirmasi pengukuran fisik langsung."
                )


# ==============================================================================
# HALAMAN 2: EKSPLORASI DATASET
# ==============================================================================
elif menu == "📊 Eksplorasi Dataset":
    st.markdown(
        """
        <div class="hero-card">
            <h2 class="hero-title">Eksplorasi Dataset Antropometri Balita</h2>
            <p class="hero-desc">Analisis deskriptif dan distribusi kelas pada dataset simulasi representatif (WHO 2006 & Permenkes RI No. 2/2020).</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    df_raw = load_dataset()
    if df_raw is None:
        st.warning("Dataset `data/dataset_stunting_balita.csv` tidak ditemukan.")
    else:
        total_n = len(df_raw)
        pct_stunting = (df_raw["status_stunting_tbu"].isin(["Stunted", "Severely Stunted"]).sum() / total_n) * 100
        pct_wasting = (df_raw["status_gizi_bbtb"].isin(["Gizi Kurang", "Gizi Buruk"]).sum() / total_n) * 100
        pct_under = (df_raw["status_berat_bbu"].isin(["Berat Badan Kurang", "Berat Badan Sangat Kurang"]).sum() / total_n) * 100

        k1, k2, k3, k4 = st.columns(4)
        with k1:
            render_kpi_card("Total Sampel", f"{total_n:,}", "Balita usia 1–59 bulan", "#172B4D")
        with k2:
            render_kpi_card("Stunting (TB/U)", f"{pct_stunting:.1f}%", "Stunted & Severely Stunted", "#D97706")
        with k3:
            render_kpi_card("Wasting (BB/TB)", f"{pct_wasting:.1f}%", "Gizi Kurang & Gizi Buruk", "#1D4ED8")
        with k4:
            render_kpi_card("Underweight (BB/U)", f"{pct_under:.1f}%", "BB Kurang & Sangat Kurang", "#DC2626")

        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

        # Filter Interaktif (tidak mengubah df_raw)
        f1, f2, f3 = st.columns(3)
        with f1:
            f_jk = st.selectbox("Filter Jenis Kelamin", ["Semua"] + sorted(df_raw["jenis_kelamin"].unique().tolist()))
        with f2:
            f_tbu = st.selectbox("Filter Kategori TB/U", ["Semua"] + sorted(df_raw["status_stunting_tbu"].unique().tolist()))
        with f3:
            min_u, max_u = int(df_raw["umur_bulan"].min()), int(df_raw["umur_bulan"].max())
            f_usia = st.slider("Rentang Usia (bulan)", min_u, max_u, (min_u, max_u))

        df_filtered = df_raw[(df_raw["umur_bulan"] >= f_usia[0]) & (df_raw["umur_bulan"] <= f_usia[1])].copy()
        if f_jk != "Semua":
            df_filtered = df_filtered[df_filtered["jenis_kelamin"] == f_jk]
        if f_tbu != "Semua":
            df_filtered = df_filtered[df_filtered["status_stunting_tbu"] == f_tbu]

        # Visualisasi Plotly
        v1, v2 = st.columns(2)
        with v1:
            tbu_counts = df_filtered["status_stunting_tbu"].value_counts().reset_index()
            tbu_counts.columns = ["Kategori", "Jumlah"]
            if HAS_PLOTLY:
                fig_donut = px.pie(
                    tbu_counts,
                    names="Kategori",
                    values="Jumlah",
                    hole=0.55,
                    title="Distribusi Kategori TB/U (Stunting)",
                    color="Kategori",
                    color_discrete_map={"Normal": "#16A34A", "Stunted": "#D97706", "Severely Stunted": "#DC2626"},
                )
                fig_donut.update_layout(margin=dict(t=45, b=10, l=10, r=10), height=340)
                st.plotly_chart(fig_donut, use_container_width=True)
            else:
                st.bar_chart(tbu_counts.set_index("Kategori"))

        with v2:
            bbtb_counts = df_filtered["status_gizi_bbtb"].value_counts().reset_index()
            bbtb_counts.columns = ["Kategori", "Jumlah"]
            if HAS_PLOTLY:
                fig_bar = px.bar(
                    bbtb_counts,
                    x="Kategori",
                    y="Jumlah",
                    title="Distribusi Kategori BB/TB (Wasting)",
                    color="Kategori",
                    text="Jumlah",
                )
                fig_bar.update_layout(margin=dict(t=45, b=10, l=10, r=10), height=340, showlegend=False)
                st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.bar_chart(bbtb_counts.set_index("Kategori"))

        st.markdown(f"#### 📋 Tabel Dataset ({len(df_filtered)} dari {total_n} sampel)")
        st.dataframe(df_filtered, use_container_width=True, height=340)


# ==============================================================================
# HALAMAN 3: EVALUASI MODEL & FEATURE IMPORTANCE
# ==============================================================================
elif menu == "📈 Evaluasi Model":
    st.markdown(
        """
        <div class="hero-card">
            <h2 class="hero-title">Evaluasi Model & Feature Importance (Bab 4)</h2>
            <p class="hero-desc">Pusat pembuktian hasil eksperimen empiris: perbandingan 18 skenario, matriks konfusi, permutation feature importance, dan validasi silang.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    emp_res = load_json_file(EMPIRICAL_PATH)
    cv_lf_res = load_json_file(CV_SMOTE_PATH)

    if emp_res is None:
        st.warning("File `empirical_results.json` tidak ditemukan.")
    else:
        tbu_det = emp_res["tbu_detailed"]
        cr_dict = tbu_det["classification_report"]
        cm_arr = tbu_det["confusion_matrix"]
        tbu_stack = emp_res["all_targets_results"]["TBU"]["scenarios"]["Skenario B (Dengan SMOTE-NC)"]["Stacking Ensemble"]

        m1, m2, m3, m4, m5 = st.columns(5)
        with m1:
            render_kpi_card("Accuracy (TB/U)", f"{cr_dict['accuracy']*100:.2f}%", "Stacking + SMOTE-NC", "#0F766E")
        with m2:
            render_kpi_card("Macro Precision", f"{cr_dict['macro avg']['precision']*100:.2f}%", "Rata-rata 3 kelas", "#172B4D")
        with m3:
            render_kpi_card("Macro Recall", f"{cr_dict['macro avg']['recall']*100:.2f}%", "Sensitivitas kelas", "#172B4D")
        with m4:
            render_kpi_card("Macro F1-Score", f"{cr_dict['macro avg']['f1-score']*100:.2f}%", "Keseimbangan metrik", "#172B4D")
        with m5:
            render_kpi_card("ROC-AUC (OvR)", f"{tbu_stack['test_roc_auc_ovr']:.4f}", "Diskriminasi kelas", "#1D4ED8")

        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
        st.markdown("#### 1. Tabel Perbandingan Model (3 Indeks × Dengan/Tanpa SMOTE-NC)")

        eval_data = []
        for t_key, t_lbl in [("TBU", "TB/U"), ("BBTB", "BB/TB"), ("BBU", "BB/U")]:
            for sc_key, sc_lbl in [("Skenario A (Tanpa SMOTE)", "Tanpa SMOTE"), ("Skenario B (Dengan SMOTE-NC)", "Dengan SMOTE-NC")]:
                for m_key, m_lbl in [("Random Forest", "Random Forest"), ("XGBoost", "XGBoost"), ("Stacking Ensemble", "Stacking")]:
                    v = emp_res["all_targets_results"][t_key]["scenarios"][sc_key][m_key]
                    if sc_key.startswith("Skenario A") or not cv_lf_res:
                        cv_acc_str = f"{v['cv_accuracy_mean']:.4f} ± {v['cv_accuracy_std']:.4f}"
                        cv_f1_str = f"{v['cv_f1_macro_mean']:.4f} ± {v['cv_f1_macro_std']:.4f}"
                    else:
                        vlf = cv_lf_res["cv_smote_leakfree"][t_lbl][m_lbl]
                        cv_acc_str = f"{vlf['cv_acc_mean']:.4f} ± {vlf['cv_acc_std']:.4f}"
                        cv_f1_str = f"{vlf['cv_f1_mean']:.4f} ± {vlf['cv_f1_std']:.4f}"
                    eval_data.append({
                        "Indeks": t_lbl,
                        "Skenario": sc_lbl,
                        "Model": m_key,
                        "CV Akurasi": cv_acc_str,
                        "CV F1": cv_f1_str,
                        "Test Akurasi": f"{v['test_accuracy']*100:.2f}%",
                        "Test F1": f"{v['test_f1_macro']*100:.2f}%",
                        "ROC-AUC": f"{v['test_roc_auc_ovr']:.4f}",
                    })
        st.dataframe(pd.DataFrame(eval_data), use_container_width=True, hide_index=True)

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        col_cm, col_fi = st.columns(2)

        with col_cm:
            st.markdown("#### 2. Confusion Matrix (Stacking TB/U)")
            labels_cm = ["Normal", "Severely Stunted", "Stunted"]
            if HAS_PLOTLY:
                fig_cm = px.imshow(
                    cm_arr,
                    x=labels_cm,
                    y=labels_cm,
                    text_auto=True,
                    color_continuous_scale="Teal",
                    labels=dict(x="Prediksi Model", y="Kelas Aktual", color="Sampel"),
                )
                fig_cm.update_layout(margin=dict(t=20, b=20, l=20, r=20), height=360)
                st.plotly_chart(fig_cm, use_container_width=True)
            else:
                st.dataframe(pd.DataFrame(cm_arr, index=labels_cm, columns=labels_cm), use_container_width=True)
            st.caption(f"Kesalahan fatal (Severely Stunted terprediksi Normal) = **{cm_arr[1][0]} sampel**.")

        with col_fi:
            st.markdown("#### 3. Permutation Feature Importance (TB/U)")
            pi_dict = tbu_det["permutation_importance"]
            label_map = {
                "berat_lahir_kg": "Berat Lahir (kg)",
                "tinggi_badan_cm": "Tinggi Badan Terkini (cm)",
                "umur_bulan": "Umur Balita (bulan)",
                "panjang_lahir_cm": "Panjang Lahir (cm)",
                "jenis_kelamin": "Jenis Kelamin",
                "berat_badan_kg": "Berat Badan Terkini (kg)",
                "asi_eksklusif": "Riwayat ASI Eksklusif",
            }
            perm_items = sorted(pi_dict.items(), key=lambda x: x[1]["mean_importance"])
            perm_df = pd.DataFrame({
                "Variabel": [label_map.get(k, k) for k, _ in perm_items],
                "Penurunan Macro F1 (%)": [round(v["mean_importance"] * 100, 2) for _, v in perm_items],
            })
            if HAS_PLOTLY:
                colors = ["#DC2626" if val < 0 else "#0F766E" for val in perm_df["Penurunan Macro F1 (%)"]]
                fig_fi = go.Figure(go.Bar(
                    x=perm_df["Penurunan Macro F1 (%)"],
                    y=perm_df["Variabel"],
                    orientation="h",
                    marker_color=colors,
                    text=perm_df["Penurunan Macro F1 (%)"].apply(lambda x: f"{x:.2f}%"),
                    textposition="outside",
                ))
                fig_fi.update_layout(margin=dict(t=20, b=20, l=20, r=40), height=360, xaxis_title="Penurunan Macro F1 (%)")
                st.plotly_chart(fig_fi, use_container_width=True)
            else:
                st.bar_chart(perm_df.set_index("Variabel"))
            st.caption("Nilai positif menunjukkan kontribusi fitur; nilai negatif mengindikasikan dilusi fitur akibat korelasi antarvariabel.")


# ==============================================================================
# HALAMAN 4: PANDUAN KLINIS
# ==============================================================================
elif menu == "📚 Panduan Klinis":
    st.markdown(
        """
        <div class="hero-card">
            <h2 class="hero-title">Panduan Klinis & Standar Antropometri</h2>
            <p class="hero-desc">Rujukan kategori Z-score berdasarkan Permenkes RI No. 2 Tahun 2020 dan peran machine learning dalam skrining awal.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.latex(r"Z\text{-score} = \frac{x_{\text{ukur}} - M}{\text{SD}}")

    g1, g2, g3 = st.columns(3)
    with g1:
        st.markdown(
            """
            <div class="ui-card">
                <div style="font-weight:700; font-size:1.05rem; color:#0F766E;">1. TB/U (Tinggi Badan / Umur)</div>
                <div style="font-size:0.83rem; color:#64748B; margin:6px 0 10px 0;">Mengukur status pertumbuhan linear jangka panjang (kronis).</div>
                <div style="font-size:0.83rem; line-height:1.7;">
                    • <b>Normal:</b> -2 SD s/d +3 SD<br>
                    • <b>Stunted (Pendek):</b> -3 SD s/d &lt; -2 SD<br>
                    • <b>Severely Stunted:</b> &lt; -3 SD
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g2:
        st.markdown(
            """
            <div class="ui-card">
                <div style="font-weight:700; font-size:1.05rem; color:#1D4ED8;">2. BB/TB (Berat / Tinggi Badan)</div>
                <div style="font-size:0.83rem; color:#64748B; margin:6px 0 10px 0;">Mengukur proporsi massa tubuh terhadap tinggi badan (akut/wasting).</div>
                <div style="font-size:0.83rem; line-height:1.7;">
                    • <b>Gizi Baik:</b> -2 SD s/d +1 SD<br>
                    • <b>Gizi Kurang:</b> -3 SD s/d &lt; -2 SD<br>
                    • <b>Gizi Buruk:</b> &lt; -3 SD
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g3:
        st.markdown(
            """
            <div class="ui-card">
                <div style="font-weight:700; font-size:1.05rem; color:#0F766E;">3. BB/U (Berat Badan / Umur)</div>
                <div style="font-size:0.83rem; color:#64748B; margin:6px 0 10px 0;">Mengukur massa tubuh total terhadap umur (underweight).</div>
                <div style="font-size:0.83rem; line-height:1.7;">
                    • <b>Normal:</b> -2 SD s/d +1 SD<br>
                    • <b>BB Kurang:</b> -3 SD s/d &lt; -2 SD<br>
                    • <b>BB Sangat Kurang:</b> &lt; -3 SD
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown("#### 🔍 Machine Learning dan Standar Antropometri")
    st.info(
        "• **Standar Antropometri & ML:** Label pelatihan diturunkan dari standar baku WHO 2006 & Permenkes RI No. 2/2020.\n"
        "• **Stacking Ensemble & SMOTE-NC:** Menggabungkan Random Forest dan XGBoost dengan penyeimbang kelas SMOTE-NC untuk menekan False Negative.\n"
        "• **Uji Ablasi Buku KIA:** Memungkinkan skrining awal berbasis riwayat kelahiran saat alat ukur fisik belum tersedia.\n"
        "• **Penegasan Klinis:** Machine learning adalah alat bantu skrining awal, bukan pengganti standar antropometri maupun diagnosis tenaga kesehatan."
    )
