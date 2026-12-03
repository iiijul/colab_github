# AI-Once, Human-Many — Zero-Cost Data & ML Learning Hub

Portal terpadu yang mendemonstrasikan pola **Asymmetric AI Leverage (*Build with Agentic AI Once, Replicate by Humans at Rp0 Forever*)**: memanfaatkan Agentic AI + *Reusable Skill* (`SKILL.md`) di sisi pengajar/kreator agar siapa pun—termasuk pengguna awam tanpa langganan AI berbayar dan tanpa instalasi Python lokal—dapat belajar *end-to-end* Data Science & Machine Learning hingga *deploy* web app gratis di Streamlit Community Cloud.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://colabgithuuub.streamlit.app/)
[![Pitch Deck PDF](https://img.shields.io/badge/Pitch%20Deck-PDF%20(8%20Slide)-2563EB?style=flat&logo=adobeacrobatreader&logoColor=white)](https://github.com/iiijul/colab_github/blob/main/docs/Pitch_Deck_Innovation_in_AIction.pdf)
[![Executive Summary PDF](https://img.shields.io/badge/Executive%20Summary-PDF%20(1%20Hal)-059669?style=flat&logo=adobeacrobatreader&logoColor=white)](https://github.com/iiijul/colab_github/blob/main/docs/Executive_Summary_OnePager.pdf)

**Live Portal Hub:** https://colabgithuuub.streamlit.app/

---

## 4 Modul Proof of Concept (Lintas Industri)

| Domain | Live App | Repository | Notebook 1-Klik |
| :--- | :--- | :--- | :--- |
| **Retail** | [superstore-jul.streamlit.app](https://superstore-jul.streamlit.app/) | [iiijul/streamlit_app](https://github.com/iiijul/streamlit_app) | [Open in Colab](https://colab.research.google.com/github/iiijul/streamlit_app/blob/main/kaggle_colab_github_streamlit.ipynb) |
| **HR / SDM** | [hranalysisjul.streamlit.app](https://hranalysisjul.streamlit.app/) | [iiijul/analisissdmjul](https://github.com/iiijul/analisissdmjul) | [Open in Colab](https://colab.research.google.com/github/iiijul/analisissdmjul/blob/main/hr_attrition_colab_github_streamlit.ipynb) |
| **Kesehatan** | [medicalcost-jul.streamlit.app](https://medicalcost-jul.streamlit.app/) | [iiijul/medicalcost-jul](https://github.com/iiijul/medicalcost-jul) | [Open in Colab](https://colab.research.google.com/github/iiijul/medicalcost-jul/blob/main/kaggle_colab_github_streamlit.ipynb) |
| **Keuangan Korporasi** | [cashmanagement-jul.streamlit.app](https://cashmanagement-jul.streamlit.app/) | [iiijul/cashmanagement-jul](https://github.com/iiijul/cashmanagement-jul) | [Open in Colab](https://colab.research.google.com/github/iiijul/cashmanagement-jul/blob/main/kaggle_colab_github_streamlit.ipynb) |

---

## Fitur Portal Hub (`streamlit_app.py`)

1. **Katalog 4 Modul Live (PoC):** Filter lintas domain & tipe ML, metrik model utama, serta tombol langsung ke **Open in Colab**, **Panduan PDF**, dan **GitHub Repo**.
2. **Bukti *Skill Compounding* (Behind the AI):** Visualisasi data Git nyata (`5 commit → 4 commit → 1 commit one-shot`) + **Kalkulator Penghematan Biaya AI** interaktif untuk kampus, instansi, dan komunitas.
3. **Blueprint Replikasi Lintas Bidang:** Peta adopsi pola *AI-Once, Human-Many* (*Rp0 marginal cost* & *Zero Hallucination at Runtime*) ke 5 bidang di luar ML: Pendidikan Sekolah, UMKM, Administrasi Desa/ASN, Kesehatan Masyarakat, serta Pajak & Kepatuhan Hukum.
4. **Alur 4 Langkah & Arsitektur:** Ringkasan perjalanan pemula dari nol hingga deploy publik tanpa AI berbayar.

---

## Cara Deploy ke Streamlit Community Cloud

1. Buka [share.streamlit.io](https://share.streamlit.io) → klik **Create app → Deploy a public app from GitHub**.
2. Pilih Repository: `iiijul/colab_github`, Branch: `main`, Main file path: `streamlit_app.py`.
3. Klik **Deploy!**.

## Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```
