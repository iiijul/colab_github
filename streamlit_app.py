import html
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

PITCH_PDF_URL = "https://github.com/iiijul/colab_github/blob/main/docs/Pitch_Deck_Innovation_in_AIction.pdf"
SUMMARY_PDF_URL = "https://github.com/iiijul/colab_github/blob/main/docs/Executive_Summary_OnePager.pdf"
PITCH_PDF_PATH = Path(__file__).parent / "docs" / "Pitch_Deck_Innovation_in_AIction.pdf"
SUMMARY_PDF_PATH = Path(__file__).parent / "docs" / "Executive_Summary_OnePager.pdf"

st.set_page_config(
    page_title="AI-Once, Human-Many — Zero-Cost Data & ML Hub",
    page_icon=":material/hub:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# THEME TOKENS & GLOBAL DESIGN SYSTEM (Light / Dark Mode WCAG High Contrast)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### :material/tune: Pengaturan Tampilan")
    dark_mode = st.toggle("Mode Gelap (Dark Mode)", value=False)
    st.divider()
    st.markdown("### :material/info: Tentang Portal")
    st.caption(
        "Portal terpadu **AI-Once, Human-Many** — mendemonstrasikan bagaimana "
        "Agentic AI + *Reusable Skill* (`SKILL.md`) membantu pengajar membangun "
        "modul pembelajaran *end-to-end* yang dapat direplikasi oleh pengguna awam "
        "dengan biaya **Rp0** tanpa langganan AI berbayar."
    )
    st.caption("Disusun oleh **Julianda Rosyadi** (`iiijul`)")
    st.divider()
    st.markdown("### :material/slideshow: Dokumen Pitch & Ringkasan")
    st.link_button(":material/picture_as_pdf: Buka Pitch Deck (PDF)", PITCH_PDF_URL, use_container_width=True)
    if PITCH_PDF_PATH.exists():
        st.download_button(
            ":material/download: Unduh Pitch Deck (PDF)",
            data=PITCH_PDF_PATH.read_bytes(),
            file_name="Pitch_Deck_Innovation_in_AIction.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    st.link_button(":material/description: Executive Summary (1 Hal.)", SUMMARY_PDF_URL, use_container_width=True)

THEMES = {
    "light": {
        "bg": "#F8FAFC",
        "surface": "#FFFFFF",
        "surface_alt": "#F1F5F9",
        "border": "#CBD5E1",
        "text": "#0F172A",
        "muted": "#334155",
        "primary": "#2563EB",
        "primary_soft": "#EFF6FF",
        "accent": "#059669",
        "accent_soft": "#ECFDF5",
        "warn": "#D97706",
        "warn_soft": "#FFFBEB",
        "danger": "#DC2626",
        "danger_soft": "#FEF2F2",
        "grid": "#E2E8F0",
        "plotly_template": "plotly_white",
    },
    "dark": {
        "bg": "#0B1120",
        "surface": "#111827",
        "surface_alt": "#1E293B",
        "border": "#334155",
        "text": "#F8FAFC",
        "muted": "#CBD5E1",
        "primary": "#60A5FA",
        "primary_soft": "#172554",
        "accent": "#34D399",
        "accent_soft": "#064E3B",
        "warn": "#FBBF24",
        "warn_soft": "#451A03",
        "danger": "#F87171",
        "danger_soft": "#450A0A",
        "grid": "#1E293B",
        "plotly_template": "plotly_dark",
    },
}
t = THEMES["dark" if dark_mode else "light"]

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    :root {{
        --bg: {t['bg']};
        --surface: {t['surface']};
        --surface-alt: {t['surface_alt']};
        --border: {t['border']};
        --text: {t['text']};
        --muted: {t['muted']};
        --primary: {t['primary']};
        --primary-soft: {t['primary_soft']};
        --accent: {t['accent']};
        --accent-soft: {t['accent_soft']};
        --warn: {t['warn']};
        --danger: {t['danger']};
    }}

    html, body, [class*="css"], .stApp {{
        font-family: 'Plus Jakarta Sans', 'Helvetica Neue', Helvetica, Arial, sans-serif !important;
        background-color: var(--bg) !important;
        color: var(--text) !important;
    }}

    [data-testid="stSidebar"] {{
        background-color: var(--surface) !important;
        border-right: 1px solid var(--border) !important;
    }}

    [data-testid="stSidebar"] * {{
        color: var(--text) !important;
    }}

    [data-testid="stHeader"] {{
        background-color: transparent !important;
    }}

    h1, h2, h3, h4, p, li, label, span {{
        color: var(--text);
    }}

    /* Inline code contrast in Light & Dark Mode */
    code {{
        background-color: var(--surface-alt) !important;
        color: var(--primary) !important;
        border: 1px solid var(--border) !important;
        padding: 1px 6px !important;
        border-radius: 5px !important;
        font-size: 0.85em !important;
    }}

    /* Primary buttons (st.link_button / st.button / st.download_button with type="primary") */
    [data-testid="stBaseLinkButton-primary"],
    [data-testid="stLinkButton"] a[data-testid*="primary"],
    [data-testid="stLinkButton"] a[kind="primary"],
    [data-testid="stBaseButton-primary"],
    button[kind="primary"] {{
        background-color: #2563EB !important;
        border: 1px solid #2563EB !important;
        color: #FFFFFF !important;
    }}
    [data-testid="stBaseLinkButton-primary"] *,
    [data-testid="stLinkButton"] a[data-testid*="primary"] *,
    [data-testid="stLinkButton"] a[kind="primary"] *,
    [data-testid="stBaseButton-primary"] *,
    button[kind="primary"] * {{
        color: #FFFFFF !important;
    }}
    [data-testid="stBaseLinkButton-primary"]:hover,
    [data-testid="stLinkButton"] a[data-testid*="primary"]:hover,
    [data-testid="stLinkButton"] a[kind="primary"]:hover,
    [data-testid="stBaseButton-primary"]:hover,
    button[kind="primary"]:hover {{
        background-color: #1D4ED8 !important;
        border-color: #1D4ED8 !important;
    }}

    /* Secondary buttons (st.link_button / st.download_button / st.button) */
    [data-testid="stBaseLinkButton-secondary"],
    [data-testid="stLinkButton"] a[data-testid*="secondary"],
    [data-testid="stLinkButton"] a:not([data-testid*="primary"]):not([kind="primary"]),
    [data-testid="stBaseButton-secondary"],
    [data-testid="stDownloadButton"] button,
    button[kind="secondary"] {{
        background-color: var(--surface-alt) !important;
        border: 1px solid var(--border) !important;
        color: var(--text) !important;
    }}
    [data-testid="stBaseLinkButton-secondary"] *,
    [data-testid="stLinkButton"] a[data-testid*="secondary"] *,
    [data-testid="stLinkButton"] a:not([data-testid*="primary"]):not([kind="primary"]) *,
    [data-testid="stBaseButton-secondary"] *,
    [data-testid="stDownloadButton"] button *,
    button[kind="secondary"] * {{
        color: var(--text) !important;
    }}
    [data-testid="stBaseLinkButton-secondary"]:hover,
    [data-testid="stLinkButton"] a[data-testid*="secondary"]:hover,
    [data-testid="stLinkButton"] a:not([data-testid*="primary"]):not([kind="primary"]):hover,
    [data-testid="stBaseButton-secondary"]:hover,
    [data-testid="stDownloadButton"] button:hover,
    button[kind="secondary"]:hover {{
        background-color: var(--primary-soft) !important;
        border-color: var(--primary) !important;
    }}

    /* Metric delta badge contrast in Light & Dark Mode */
    [data-testid="stMetricDelta"] {{
        background-color: var(--surface-alt) !important;
        color: var(--muted) !important;
        border-radius: 999px !important;
        padding: 2px 8px !important;
    }}
    [data-testid="stMetricDelta"] * {{
        color: var(--muted) !important;
    }}

    /* Tabs, Selectbox, NumberInput, Sliders in Dark & Light Mode */
    [data-testid="stTabs"] button[role="tab"] {{
        color: var(--muted) !important;
    }}
    [data-testid="stTabs"] button[role="tab"][aria-selected="true"],
    [data-testid="stTabs"] button[role="tab"][aria-selected="true"] * {{
        color: var(--primary) !important;
    }}
    [data-baseweb="select"] > div,
    [data-baseweb="input"] > div,
    [data-baseweb="base-input"] {{
        background-color: var(--surface) !important;
        border-color: var(--border) !important;
        color: var(--text) !important;
    }}
    [data-baseweb="select"] *,
    [data-baseweb="input"] input {{
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
    }}
    [data-baseweb="popover"] [data-baseweb="menu"],
    [data-baseweb="popover"] ul {{
        background-color: var(--surface) !important;
        border: 1px solid var(--border) !important;
    }}
    [data-baseweb="popover"] li {{
        background-color: var(--surface) !important;
        color: var(--text) !important;
    }}
    [data-baseweb="popover"] li:hover {{
        background-color: var(--primary-soft) !important;
    }}
    [data-testid="stSliderTickBarMin"],
    [data-testid="stSliderTickBarMax"],
    [data-testid="stThumbValue"] {{
        color: var(--text) !important;
    }}

    .hero-box {{
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 18px;
        display: flex;
        align-items: center;
        gap: 18px;
    }}
    .hero-icon {{
        width: 56px;
        height: 56px;
        min-width: 56px;
        border-radius: 14px;
        background: var(--primary-soft);
        border: 1px solid var(--primary);
        display: flex;
        align-items: center;
        justify-content: center;
    }}
    .hero-title {{
        font-size: 1.65rem;
        font-weight: 800;
        line-height: 1.2;
        margin: 0 0 6px 0;
        color: var(--text);
    }}
    .hero-sub {{
        font-size: 0.96rem;
        color: var(--muted);
        margin: 0;
        line-height: 1.5;
    }}
    .pill {{
        display: inline-block;
        font-size: 0.74rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 999px;
        background: var(--primary-soft);
        color: var(--primary);
        border: 1px solid var(--border);
        margin-right: 6px;
        margin-bottom: 6px;
    }}
    .pill-green {{
        background: var(--accent-soft);
        color: var(--accent);
    }}
    .card {{
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 18px 20px;
        margin-bottom: 14px;
    }}
    .card-title {{
        font-size: 1.08rem;
        font-weight: 700;
        margin: 0 0 6px 0;
        color: var(--text);
    }}
    .card-desc {{
        font-size: 0.9rem;
        color: var(--muted);
        line-height: 1.5;
        margin: 0 0 10px 0;
    }}
    .metric-strip {{
        background: var(--surface-alt);
        border: 1px solid var(--border);
        border-radius: 10px;
        padding: 10px 12px;
        font-size: 0.85rem;
        color: var(--text);
        margin-bottom: 12px;
    }}
    .insight-banner {{
        background: var(--primary-soft);
        border-left: 4px solid var(--primary);
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 16px;
        color: var(--text);
        font-size: 0.92rem;
        line-height: 1.55;
    }}
    [data-testid="stMetric"] {{
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        padding: 14px 16px !important;
    }}
    [data-testid="stMetricLabel"] p {{
        color: var(--muted) !important;
        font-weight: 600 !important;
    }}
    [data-testid="stMetricValue"] {{
        color: var(--text) !important;
        font-weight: 800 !important;
    }}
    .styled-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 0.88rem;
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 10px;
        overflow: hidden;
    }}
    .styled-table th {{
        background: var(--surface-alt);
        color: var(--text);
        text-align: left;
        padding: 10px 12px;
        border-bottom: 1px solid var(--border);
        font-weight: 700;
    }}
    .styled-table td {{
        padding: 10px 12px;
        border-bottom: 1px solid var(--border);
        color: var(--text);
        vertical-align: top;
        line-height: 1.45;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


def style_fig(fig: go.Figure, title: str, subtitle: str, height: int = 410, show_legend: bool = True) -> go.Figure:
    fig.update_layout(
        template=t["plotly_template"],
        paper_bgcolor=t["surface"],
        plot_bgcolor=t["surface"],
        font=dict(family="Plus Jakarta Sans, Helvetica Neue, Helvetica, Arial, sans-serif", color=t["text"], size=12),
        title=dict(
            text=f"<b>{title}</b><br><span style='font-size:12px;color:{t['muted']}'>{subtitle}</span>",
            x=0.01,
            y=0.96,
            xanchor="left",
            yanchor="top",
        ),
        margin=dict(l=48, r=28, t=105, b=52),
        height=height,
        showlegend=show_legend,
        legend=dict(orientation="h", x=0.0, y=1.03, xanchor="left", yanchor="bottom", bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(showgrid=False, linecolor=t["border"], tickfont=dict(color=t["muted"]))
    fig.update_yaxes(gridcolor=t["grid"], linecolor=t["border"], tickfont=dict(color=t["muted"]))
    return fig


# ---------------------------------------------------------------------------
# DATA: 4 LIVE POC MODULES & 5 CROSS-DOMAIN REPLICATION BLUEPRINTS
# ---------------------------------------------------------------------------
MODULES = [
    {
        "domain": "Retail & E-Commerce",
        "ml_type": "Regresi",
        "repo": "streamlit_app",
        "live_url": "https://superstore-jul.streamlit.app/",
        "title": "Superstore Profit Analytics & Margin Predictor",
        "dataset": "vivek468/superstore-dataset-final (9.994 transaksi, 21 kolom)",
        "model": "Random Forest Regressor (Target: Profit Margin)",
        "metric_highlight": "Rekonstruksi Profit = Sales × Prediksi Margin agar tahan outlier skala",
        "notebook": "kaggle_colab_github_streamlit.ipynb",
        "stage_note": "Modul 1 — Pembentukan fondasi arsitektur 4-tab & desain Dark/Light Mode",
    },
    {
        "domain": "HR / Manajemen SDM",
        "ml_type": "Klasifikasi",
        "repo": "analisissdmjul",
        "live_url": "https://hranalysisjul.streamlit.app/",
        "title": "IBM HR Analytics & Attrition Risk Predictor",
        "dataset": "pavansubhasht/ibm-hr-analytics-attrition-dataset (1.470 karyawan, 16,1% resign)",
        "model": "Random Forest (Threshold 0.40 · Stratified 5-Fold CV)",
        "metric_highlight": "CV ROC-AUC 80,00% · Holdout ROC-AUC 77,54% · Recall Resign 59,57%",
        "notebook": "hr_attrition_colab_github_streamlit.ipynb",
        "stage_note": "Modul 2 — 5 commit (24 mnt) · Menambahkan aturan anti-leakage CV ke SKILL.md",
    },
    {
        "domain": "Kesehatan & Asuransi",
        "ml_type": "Regresi",
        "repo": "medicalcost-jul",
        "live_url": "https://medicalcost-jul.streamlit.app/",
        "title": "Medical Cost Analytics & Insurance Charge Predictor",
        "dataset": "mirichoi0218/insurance (1.338 → 1.337 peserta unik)",
        "model": "Gradient Boosting Regressor (max_depth=3 · 5-Model Benchmark)",
        "metric_highlight": "5-Fold CV R² 84,19% ± 2,44% · Holdout R² 90,19% · MAE $2.492",
        "notebook": "kaggle_colab_github_streamlit.ipynb",
        "stage_note": "Modul 3 — 4 commit (15 mnt) · Menambahkan Audit 4-Lapis & Zero-Overlap Plotly",
    },
    {
        "domain": "Keuangan Korporasi",
        "ml_type": "Klasifikasi",
        "repo": "cashmanagement-jul",
        "live_url": "https://cashmanagement-jul.streamlit.app/",
        "title": "Corporate Liquidity & Cash Flow Risk Analytics",
        "dataset": "fedesoriano/company-bankruptcy-prediction (6.819 perusahaan, 3,23% distress)",
        "model": "Logistic Regression + QuantileTransformer (5-Model Benchmark)",
        "metric_highlight": "5-Fold CV ROC-AUC 92,78% · Holdout 94,73% · Recall Distress 88,64%",
        "notebook": "kaggle_colab_github_streamlit.ipynb",
        "stage_note": "Modul 4 — 1 commit (One-Shot, ~20 mnt) · Bukti kematangan SKILL.md",
    },
]

CROSS_DOMAINS = [
    {
        "bidang": "Pendidikan Sekolah (STEM & Ekonomi)",
        "masalah": "Sekolah di daerah tidak punya lab komputer mahal atau langganan AI untuk tiap siswa.",
        "peran_ai": "Guru/kurator memakai Agentic AI + SKILL.md sekali untuk membuat simulasi interaktif (Fisika, Kimia, Ekonomi) berbasis HTML/Streamlit + lembar kerja PDF.",
        "user_awam": "Siswa cukup membuka 1 link browser (atau file offline) di HP/laptop sederhana tanpa akun AI apa pun.",
        "keunggulan": "Rp0 biaya siswa · Simulasi deterministik yang konsisten dengan kurikulum.",
    },
    {
        "bidang": "UMKM & Keuangan Mikro",
        "masalah": "Pemilik usaha kecil kesulitan menghitung HPP, titik impas (BEP), dan arus kas, serta tidak familiar dengan prompt AI.",
        "peran_ai": "Pendamping UMKM memakai AI + SKILL.md untuk membuat template kalkulator HPP, arus kas, & early warning stok (Google Sheets / Web App gratis).",
        "user_awam": "Pemilik UMKM cukup salin template (Make a Copy) dan input penjualan harian untuk memperoleh laporan laba-rugi otomatis.",
        "keunggulan": "Nol biaya langganan · Nol risiko salah hitung akibat halusinasi LLM.",
    },
    {
        "bidang": "Administrasi Publik & Desa (ASN)",
        "masalah": "Perangkat desa / staf non-IT kewalahan menyusun rekap pelaporan rutin dan visualisasi transparansi anggaran (APBDes).",
        "peran_ai": "Tim IT pusat/daerah memakai AI + SKILL.md untuk membangun dashboard transparansi & generator laporan PDF standar.",
        "user_awam": "Staf non-IT cukup mengunggah file Excel rutin di browser untuk langsung mendapatkan grafik & PDF siap cetak.",
        "keunggulan": "Standar pelaporan seragam di ribuan unit kerja dengan biaya marginal Rp0.",
    },
    {
        "bidang": "Kesehatan Masyarakat (Posyandu/Klinik)",
        "masalah": "Kader posyandu membutuhkan alat skrining risiko gizi/stunting yang cepat, akurat, dan tidak bergantung pada AI berbayar.",
        "peran_ai": "Tenaga ahli kesehatan + AI + SKILL.md menyusun alat skrining berbasis aturan klinis Kemenkes/WHO yang terverifikasi.",
        "user_awam": "Kader cukup menginput berat/tinggi balita di browser HP untuk melihat status risiko dan panduan tindak lanjut.",
        "keunggulan": "Zero hallucination at runtime · Aman untuk keputusan berbasis pedoman klinis.",
    },
    {
        "bidang": "Pajak, HR & Kepatuhan Hukum",
        "masalah": "Tim finance/HR perusahaan kecil sering ragu menghitung PPh 21, pesangon, atau BPJS sesuai regulasi terbaru.",
        "peran_ai": "Praktisi pajak/hukum + AI + SKILL.md membangun simulator perhitungan & checklist kepatuhan lengkap dengan rujukan pasal.",
        "user_awam": "Staf cukup mengisi angka gaji/masa kerja di simulator web untuk mendapatkan hasil akurat beserta dasar hukumnya.",
        "keunggulan": "Dapat diaudit secara transparan · Bebas dari perubahan jawaban acak LLM.",
    },
]

# ---------------------------------------------------------------------------
# HERO HEADER
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="hero-box">
        <div class="hero-icon">
            <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{t['primary']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="5" r="3"/><circle cx="5" cy="19" r="3"/><circle cx="19" cy="19" r="3"/>
                <line x1="10.5" y1="7.5" x2="6.5" y2="16.5"/><line x1="13.5" y1="7.5" x2="17.5" y2="16.5"/>
                <line x1="8" y1="19" x2="16" y2="19"/>
            </svg>
        </div>
        <div>
            <div class="hero-title">AI-Once, Human-Many — Zero-Cost Data & ML Learning Hub</div>
            <p class="hero-sub">
                <b>Build with Agentic AI Once, Replicate by Humans at Rp0 Forever.</b>
                Memanfaatkan Agentic AI &amp; Reusable Skill (<code>SKILL.md</code>) di sisi pengajar agar pengguna awam
                tanpa langganan AI berbayar dapat belajar analisis data, melatih model ML, dan men-deploy web app sendiri
                hanya dari <b>1 file Google Colab</b>.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Modul Proof of Concept", "4 Live Apps", delta="Retail · HR · Kesehatan · Keuangan", delta_color="off")
k2.metric("Biaya Pengguna Akhir", "Rp0 / bulan", delta="Tanpa langganan AI & 0 install lokal", delta_color="off")
k3.metric("Efisiensi Skill Compounding", "5 → 4 → 1", delta="Commit perbaikan hingga One-Shot", delta_color="off")
k4.metric("Risiko Halusinasi Runtime", "0%", delta="Artefak deterministik teraudit", delta_color="off")

st.markdown("")
doc_c1, doc_c2, doc_c3 = st.columns([2, 2, 2])
doc_c1.link_button(":material/picture_as_pdf: Pitch Deck (PDF 8 Slide)", PITCH_PDF_URL, type="primary", use_container_width=True)
doc_c2.link_button(":material/description: Executive Summary (PDF 1 Hal.)", SUMMARY_PDF_URL, use_container_width=True)
doc_c3.link_button(":material/code: GitHub Portal Hub", "https://github.com/iiijul/colab_github", use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    ":material/hub: Katalog 4 Modul (PoC)",
    ":material/auto_awesome: Bukti Skill Compounding & Dampak",
    ":material/public: Blueprint Replikasi Lintas Bidang",
    ":material/rocket_launch: Alur 4 Langkah & Arsitektur",
])

# ---------------------------------------------------------------------------
# TAB 1: KATALOG 4 MODUL LIVE (POC)
# ---------------------------------------------------------------------------
with tab1:
    st.markdown(
        """
        <div class="insight-banner">
            <b>4 Bukti Nyata Lintas Industri:</b> Setiap modul di bawah ini telah dilengkapi
            <b>1 file Colab plug-and-play</b> (form <code>Cell 0</code> anti-403), dataset Kaggle otomatis,
            aplikasi Streamlit 4-tab (Dark/Light Mode), dan <b>Panduan Replikasi PDF 2 halaman</b> dari nol.
        </div>
        """,
        unsafe_allow_html=True,
    )

    f_col1, f_col2 = st.columns([2, 3])
    with f_col1:
        filter_type = st.radio("Filter Tipe Machine Learning:", ["Semua", "Klasifikasi", "Regresi"], horizontal=True)
    filtered = [m for m in MODULES if filter_type == "Semua" or m["ml_type"] == filter_type]

    for idx in range(0, len(filtered), 2):
        cols = st.columns(2)
        for col, mod in zip(cols, filtered[idx : idx + 2]):
            repo = mod["repo"]
            nb = mod["notebook"]
            colab_url = f"https://colab.research.google.com/github/iiijul/{repo}/blob/main/{nb}"
            pdf_url = f"https://github.com/iiijul/{repo}/blob/main/Panduan_Replikasi_Project.pdf"
            repo_url = f"https://github.com/iiijul/{repo}"
            with col:
                st.markdown(
                    f"""
                    <div class="card">
                        <div>
                            <span class="pill">{html.escape(mod['domain'])}</span>
                            <span class="pill pill-green">{html.escape(mod['ml_type'])}</span>
                        </div>
                        <div class="card-title">{html.escape(mod['title'])}</div>
                        <p class="card-desc">
                            <b>Dataset:</b> {html.escape(mod['dataset'])}<br/>
                            <b>Model:</b> {html.escape(mod['model'])}
                        </p>
                        <div class="metric-strip">
                            <b>Hasil Utama:</b> {html.escape(mod['metric_highlight'])}<br/>
                            <span style="font-size:0.8rem;color:{t['muted']}">{html.escape(mod['stage_note'])}</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                r1a, r1b = st.columns(2)
                r1a.link_button(":material/open_in_new: Buka Live App", mod["live_url"], type="primary", use_container_width=True)
                r1b.link_button(":material/play_circle: Open in Colab", colab_url, use_container_width=True)
                r2a, r2b = st.columns(2)
                r2a.link_button(":material/description: Panduan PDF", pdf_url, use_container_width=True)
                r2b.link_button(":material/code: GitHub Repo", repo_url, use_container_width=True)
                st.markdown("<br>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# TAB 2: BUKTI SKILL COMPOUNDING & KALKULATOR DAMPAK
# ---------------------------------------------------------------------------
with tab2:
    st.markdown(
        """
        <div class="insight-banner">
            <b>Mengapa ini bukan sekadar "minta AI bikin kode"?</b> Setiap kali ditemukan kelemahan di satu modul
            (seperti <i>model selection leakage</i> atau judul grafik tumpang tindih), pelajaran tersebut langsung
            dibakukan ke dalam <code>.agents/skills/colab-streamlit-analytics/SKILL.md</code>. Hasilnya terukur
            langsung di riwayat Git: jumlah iterasi perbaikan turun dari <b>5 commit → 4 commit → 1 commit one-shot</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    c_left, c_right = st.columns(2)

    with c_left:
        df_evo = pd.DataFrame([
            {"Proyek": "1. HR Attrition\n(analisissdmjul)", "Commit": 5, "Catatan": "Fix test leakage + CV 5-Fold -> update SKILL.md"},
            {"Proyek": "2. Medical Cost\n(medicalcost-jul)", "Commit": 4, "Catatan": "Audit 4-Lapis + Zero-Overlap Plotly -> update SKILL.md"},
            {"Proyek": "3. Cash Management\n(cashmanagement-jul)", "Commit": 1, "Catatan": "One-Shot Build (~20 mnt) berkat SKILL.md matang"},
        ])
        fig_evo = go.Figure(
            go.Bar(
                x=df_evo["Proyek"],
                y=df_evo["Commit"],
                text=[f"{v} commit" for v in df_evo["Commit"]],
                textposition="outside",
                cliponaxis=False,
                marker_color=[t["warn"], t["primary"], t["accent"]],
                customdata=df_evo["Catatan"],
                hovertemplate="<b>%{x}</b><br>Jumlah Commit Build: %{y}<br>Pelajaran: %{customdata}<extra></extra>",
                textfont=dict(color=t["text"], size=12),
            )
        )
        fig_evo.update_yaxes(title_text="Jumlah Commit Build", range=[0, 6.3])
        fig_evo = style_fig(
            fig_evo,
            "Kurva Efisiensi Skill Compounding (Data Git Nyata)",
            "Pembakuan SKILL.md memangkas iterasi perbaikan sebesar 80% hingga One-Shot",
            show_legend=False,
        )
        st.plotly_chart(fig_evo, use_container_width=True)

    with c_right:
        users_axis = [10, 50, 100, 250, 500, 1000]
        paid_ai_cost = [u * 20 for u in users_axis]  # $20 / user / bulan
        ai_once_cost = [20 for _ in users_axis]      # 1 akun pengajar saja ($20/bln)

        fig_cost = go.Figure()
        fig_cost.add_trace(
            go.Scatter(
                x=users_axis,
                y=paid_ai_cost,
                mode="lines+markers",
                name="Model Konvensional ($20/user/bln)",
                line=dict(color=t["danger"], width=3),
                hovertemplate="Peserta: %{x:,}<br>Biaya Bulanan: $%{y:,.0f}<extra></extra>",
            )
        )
        fig_cost.add_trace(
            go.Scatter(
                x=users_axis,
                y=ai_once_cost,
                mode="lines+markers",
                name="AI-Once, Human-Many (1 Kreator, $0/user)",
                line=dict(color=t["accent"], width=3),
                hovertemplate="Peserta: %{x:,}<br>Biaya Bulanan: $%{y:,.0f}<extra></extra>",
            )
        )
        fig_cost.update_xaxes(title_text="Jumlah Peserta / Pengguna Akhir")
        fig_cost.update_yaxes(title_text="Estimasi Biaya AI per Bulan (USD)", tickprefix="$", range=[0, 23000])
        fig_cost = style_fig(
            fig_cost,
            "Skalabilitas Biaya: Konvensional vs AI-Once, Human-Many",
            "Biaya marginal per pengguna baru = Rp0 (tidak membengkak saat peserta bertambah)",
            show_legend=True,
        )
        st.plotly_chart(fig_cost, use_container_width=True)

    st.subheader(":material/calculate: Simulator Penghematan Biaya Institusi / Kampus")
    s1, s2, s3 = st.columns([2, 2, 1])
    with s1:
        n_learners = st.slider("Jumlah Peserta / Siswa / Pegawai", min_value=10, max_value=5000, value=250, step=10)
    with s2:
        n_months = st.slider("Durasi Program Pelatihan (Bulan)", min_value=1, max_value=12, value=6, step=1)
    with s3:
        fx_rate = st.number_input("Kurs USD/IDR", min_value=10000, max_value=25000, value=16000, step=500)

    conv_usd = n_learners * 20 * n_months
    once_usd = 20 * n_months
    saved_usd = max(0, conv_usd - once_usd)
    saved_idr = saved_usd * fx_rate

    m1, m2, m3 = st.columns(3)
    m1.metric("Biaya Jika Tiap User Berlangganan AI", f"${conv_usd:,.0f}", delta=f"Rp {conv_usd * fx_rate / 1e6:,.1f} Juta", delta_color="off")
    m2.metric("Biaya Pola AI-Once (1 Pengajar)", f"${once_usd:,.0f}", delta="User akhir tetap Rp0", delta_color="off")
    m3.metric("Total Penghematan Institusi", f"${saved_usd:,.0f}", delta=f"Hemat Rp {saved_idr / 1e6:,.1f} Juta ({saved_usd / conv_usd * 100:.1f}%)")

# ---------------------------------------------------------------------------
# TAB 3: BLUEPRINT REPLIKASI LINTAS BIDANG
# ---------------------------------------------------------------------------
with tab3:
    st.markdown(
        """
        <div class="insight-banner">
            <b>Melampaui Literasi Data &amp; ML:</b> Pola <i>"AI Sekali di Sisi Ahli, Dipakai Semua Tanpa AI di Sisi Pengguna"</i>
            bersifat universal. Keempat repo ML di Tab 1 adalah <b>Proof of Concept</b> bahwa mesin yang sama
            (<code>Agentic AI + SKILL.md + Zero-Cost Cloud</code>) dapat direplikasi ke berbagai sektor publik dan bisnis.
        </div>
        """,
        unsafe_allow_html=True,
    )

    selected_domain = st.selectbox(
        "Pilih Bidang untuk Melihat Blueprint Replikasi Detail:",
        [d["bidang"] for d in CROSS_DOMAINS],
    )
    d_sel = next(d for d in CROSS_DOMAINS if d["bidang"] == selected_domain)

    b_col1, b_col2, b_col3 = st.columns(3)
    with b_col1:
        st.markdown(
            f"""
            <div class="card">
                <span class="pill">Lapisan 1 · Masalah Lapangan</span>
                <div class="card-title">{html.escape(d_sel['bidang'])}</div>
                <p class="card-desc">{html.escape(d_sel['masalah'])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with b_col2:
        st.markdown(
            f"""
            <div class="card">
                <span class="pill">Lapisan 2 · AI-Once (Kreator/Ahli)</span>
                <div class="card-title">Dibangun 1x dengan AI + SKILL.md</div>
                <p class="card-desc">{html.escape(d_sel['peran_ai'])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with b_col3:
        st.markdown(
            f"""
            <div class="card">
                <span class="pill pill-green">Lapisan 3 · Zero-AI End-User</span>
                <div class="card-title">Dipakai Semua Orang (Rp0)</div>
                <p class="card-desc">{html.escape(d_sel['user_awam'])}<br/><br/><b>Dampak:</b> {html.escape(d_sel['keunggulan'])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader(":material/table_chart: Ringkasan Peta Replikasi 5 Sektor Non-ML")
    rows_html = "".join(
        f"<tr>"
        f"<td><b>{html.escape(d['bidang'])}</b></td>"
        f"<td>{html.escape(d['peran_ai'])}</td>"
        f"<td>{html.escape(d['user_awam'])}</td>"
        f"<td>{html.escape(d['keunggulan'])}</td>"
        f"</tr>"
        for d in CROSS_DOMAINS
    )
    st.markdown(
        f"""
        <table class="styled-table">
            <thead>
                <tr>
                    <th style="width:18%">Bidang</th>
                    <th style="width:30%">AI-Once (Dibangun 1x oleh Ahli)</th>
                    <th style="width:30%">Zero-AI User (Dipakai User Awam)</th>
                    <th style="width:22%">Keunggulan Utama</th>
                </tr>
            </thead>
            <tbody>{rows_html}</tbody>
        </table>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# TAB 4: ALUR 4 LANGKAH & ARSITEKTUR
# ---------------------------------------------------------------------------
with tab4:
    st.subheader(":material/checklist: Perjalanan Pemula: Dari Nol Hingga Punya Web App Sendiri (< 5 Menit)")
    steps = [
        ("Langkah 1", "Siapkan Repo Kosong GitHub", "Buat repo kosong di GitHub (tanpa centang README) + buat Fine-grained PAT dengan izin Contents: Read and write."),
        ("Langkah 2", "Buka 1 Link Colab & Secrets", "Klik tombol Open in Colab di Tab 1, simpan token ke Colab Secrets sebagai GITHUB_TOKEN, lalu aktifkan sakelar Notebook access."),
        ("Langkah 3", "Isi Cell 0 & Klik Run All", "Isi TARGET_USER dan TARGET_REPO di form Cell 0 (jangan ubah sel lain). Colab otomatis mengunduh Kaggle, melatih model, & push ke GitHub."),
        ("Langkah 4", "1x Klik Deploy di Streamlit", "Buka share.streamlit.io, pilih repo Anda (branch main, file app.py), lalu klik Deploy — web app langsung online gratis!"),
    ]
    st_cols = st.columns(4)
    for col, (tag, title, desc) in zip(st_cols, steps):
        with col:
            st.markdown(
                f"""
                <div class="card">
                    <span class="pill">{tag}</span>
                    <div class="card-title">{title}</div>
                    <p class="card-desc">{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.subheader(":material/architecture: Arsitektur 3 Lapis & Tech Stack (100% Free-Tier untuk Pengguna Akhir)")
    arch_items = [
        ("Agentic AI + SKILL.md", "Digunakan 1x di sisi pengajar untuk membakukan audit leakage, 5-Fold CV, desain UI WCAG, dan PDF panduan."),
        ("KaggleHub + Google Colab", "Akuisisi dataset publik tanpa kaggle.json dan eksekusi training cloud gratis tanpa install Python lokal."),
        ("GitHub + HTTP Extraheader", "Penyimpanan artefak terbuka & push aman tanpa pernah menyimpan token di URL remote atau .git/config."),
        ("Streamlit Community Cloud", "Hosting publik gratis untuk dashboard analitik 4-tab & simulator prediksi interaktif."),
    ]
    a_cols = st.columns(2)
    for i, (name, desc) in enumerate(arch_items):
        with a_cols[i % 2]:
            st.markdown(
                f"""
                <div class="card">
                    <div class="card-title">{name}</div>
                    <p class="card-desc">{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
