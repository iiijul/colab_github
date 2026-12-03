# AI-Once, Human-Many — Zero-Cost Data & ML Learning Hub

Portal terpadu yang mendemonstrasikan pola **Asymmetric AI Leverage (*Build with Agentic AI Once, Replicate by Humans at Rp0 Forever*)**: memanfaatkan Agentic AI + *Reusable Skill* (`SKILL.md`) di sisi pengajar/kreator agar siapa pun—termasuk pengguna awam tanpa langganan AI berbayar dan tanpa instalasi Python lokal—dapat belajar *end-to-end* Data Science & Machine Learning hingga *deploy* web app gratis di Streamlit Community Cloud.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://colabgithuuub.streamlit.app/)

**Live Portal Hub:** https://colabgithuuub.streamlit.app/

---

## 4 Modul Proof of Concept (Lintas Industri)

| Domain | Repository | Tipe ML & Model Terpilih | Notebook 1-Klik |
| :--- | :--- | :--- | :--- |
| **Retail** | [iiijul/streamlit_app](https://github.com/iiijul/streamlit_app) | Regresi Profit Margin — Random Forest | [Open in Colab](https://colab.research.google.com/github/iiijul/streamlit_app/blob/main/kaggle_colab_github_streamlit.ipynb) |
| **HR / SDM** | [iiijul/analisissdmjul](https://github.com/iiijul/analisissdmjul) | Klasifikasi Attrition — Random Forest (5-Fold CV) | [Open in Colab](https://colab.research.google.com/github/iiijul/analisissdmjul/blob/main/hr_attrition_colab_github_streamlit.ipynb) |
| **Kesehatan** | [iiijul/medicalcost-jul](https://github.com/iiijul/medicalcost-jul) | Regresi Biaya Medis — Gradient Boosting (depth=3) | [Open in Colab](https://colab.research.google.com/github/iiijul/medicalcost-jul/blob/main/kaggle_colab_github_streamlit.ipynb) |
| **Keuangan Korporasi** | [iiijul/cashmanagement-jul](https://github.com/iiijul/cashmanagement-jul) | Klasifikasi Financial Distress — Logistic Regression (Quantile) | [Open in Colab](https://colab.research.google.com/github/iiijul/cashmanagement-jul/blob/main/kaggle_colab_github_streamlit.ipynb) |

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
