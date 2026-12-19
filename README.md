# HR MOI Brands | Candidate Matching & Recruitment Acceleration

Dashboard analitik rekrutmen dan sistem pencocokan kandidat (*candidate matching*) berbasis Streamlit untuk portofolio brand MOI Brands (**Salad MOI**, **EatFit**, **Hola Jus**, dan **Kopi Buah**).

Aplikasi ini membantu tim HR mempercepat skrining awal dengan memberi peringkat kandidat secara terstruktur berdasarkan 5 dimensi kualifikasi serta memetakan *bottleneck* dalam proses seleksi.

## Fitur & Halaman Aplikasi

1. **Matching & Ranking (`pages/1_dashboard.py`)**
   - Filter lowongan berdasarkan brand dan posisi.
   - Ringkasan KPI jumlah kandidat (`Total Candidates`, `Qualified`, `Under Review`, `Not Qualified`).
   - Filter status kualifikasi dan inspeksi profil kandidat lengkap dengan grafik radar 5 dimensi, analisis *skill gap* (*matched*, *missing*, dan *bonus skills*), serta tombol aksi kandidat (`Fast-Track Interview`, `Simpan Talent Pool`, `Beri Feedback`).
   - Tabel peringkat lengkap pelamar yang sesuai dengan lowongan terpilih.

2. **Talent Sourcing (`pages/3_talent_sourcing.py`)**
   - Pencarian proaktif di seluruh basis data kandidat (`1.300` kandidat) untuk posisi target.
   - Filter posisi serupa dan minimal pengalaman kerja.
   - Kustomisasi bobot 5 dimensi penilaian secara dinamis dengan normalisasi otomatis.
   - Ekspor daftar *shortlist* kandidat ke format CSV.

3. **Recruitment Analytics (`pages/2_analytics.py`)**
   - Visualisasi *recruitment funnel* dari tahap `CV Screening` hingga `Hired` (dari `1.637` lamaran, `872` atau `53,3%` berhenti di `CV Screening`).
   - Diagram penyebab gugur utama di tahap `CV Screening`.
   - Analisis rata-rata *days-to-hire* per brand dan per departemen.
   - Simulasi interaktif penghematan jam kerja recruiter dan percepatan waktu rekrutmen.

4. **Teams (`pages/4_teams.py`)**
   - Informasi tim pengembang proyek.

5. **Dukungan Light & Dark Mode Instan**
   - Dikonfigurasi melalui `.streamlit/config.toml` (`[theme.light]` dan `[theme.dark]`).
   - Warna komponen dan grafik Plotly menyesuaikan tema aktif di sisi browser sehingga pergantian tema melalui menu `⋮ → Settings` langsung diterapkan tanpa perlu *refresh* halaman.

## Metodologi Penilaian (Matching Engine)

Implementasi berada di `src/matching_engine.py`. Skor kecocokan dihitung dalam skala `0–100` dengan bobot default:

| Dimensi | Bobot Default | Logika Perhitungan |
| --- | :---: | --- |
| **Skill Overlap** | 50% | Rasio *skill* wajib lowongan yang dimiliki kandidat |
| **Pendidikan** | 15% | `1.0` jika `edu_rank >= min_edu_rank`, selain itu proporsional |
| **Pengalaman** | 15% | `1.0` jika `experience_years >= min_experience_years`, selain itu proporsional |
| **Kesesuaian Gaji** | 10% | `1.0` jika `expected_salary <= salary_max`, selain itu dikurangi penalti `2x` rasio kelebihan |
| **Lokasi / Relokasi** | 10% | `1.0` jika kota sama atau kandidat bersedia relokasi (`willing_relocate`), selain itu `0.0` |

**Kategori Triage:**
- **Qualified**: skor `>= 85.0`
- **Under Review**: skor `70.0 - 84.9`
- **Not Qualified**: skor `< 70.0`

## Struktur Direktori

```text
business_question_moi/
├── .streamlit/
│   └── config.toml                # Konfigurasi tema Light & Dark beserta sidebar
├── components/
│   ├── candidate_inspector.py     # Komponen inspeksi kandidat & radar chart
│   ├── kpi_cards.py               # Komponen kartu metrik KPI
│   ├── styles.py                  # Styling global adaptif tema & ukuran logo sidebar
│   └── theme.py                   # Palet warna mid-tone & helper layout Plotly
├── data/
│   ├── raw/                       # Data mentah CSV (candidates, job_openings, applications)
│   └── processed/                 # Data hasil pembersihan & hasil top-3 matching
├── notebooks/
│   ├── Analisis_Rekrutmen_EDA_Cleaning.ipynb
│   └── Identifikasi_Kandidat_Sesuai_Kualifikasi_MOI.ipynb
├── pages/
│   ├── 1_dashboard.py             # Matching & Ranking
│   ├── 2_analytics.py             # Recruitment Analytics
│   ├── 3_talent_sourcing.py       # Talent Sourcing
│   └── 4_teams.py                 # Teams
├── src/
│   ├── data_loader.py             # Loader dataset CSV dengan st.cache_data
│   ├── matching_engine.py         # Perhitungan skor & ranking kandidat
│   └── public/icons/moi-fresh.png # Logo aplikasi & favicon
├── app.py                         # Entry point & navigasi multi-halaman Streamlit
└── requirements.txt               # Daftar dependensi Python
```

## Ringkasan Dataset

| File | Jumlah Baris | Jumlah Kolom |
| --- | :---: | :---: |
| `data/raw/candidates_raw.csv` | 1.330 | 17 |
| `data/raw/job_openings_raw.csv` | 52 | 19 |
| `data/raw/applications_raw.csv` | 1.667 | 20 |
| `data/processed/candidates_clean.csv` | 1.300 | 28 |
| `data/processed/job_openings_clean.csv` | 52 | 26 |
| `data/processed/applications_clean.csv` | 1.637 | 22 |
| `data/processed/candidate_job_matching_top3.csv` | 156 | 9 |

Cakupan departemen dalam dataset lowongan: *Business Development*, *Finance*, *Human Resources*, *Marketing*, *Operations*, *Quality & Production*, dan *Supply Chain*.

## Cara Menjalankan Secara Lokal

1. **Clone repository dan masuk ke direktori proyek**
   ```bash
   git clone <url-repository>
   cd business_question_moi
   ```

2. **Buat dan aktifkan virtual environment**
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - macOS / Linux:
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependensi**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi Streamlit**
   ```bash
   streamlit run app.py
   ```

5. **Buka di browser**
   Akses alamat lokal yang tampil di terminal (umumnya `http://localhost:8501`). Untuk mengganti tema Light/Dark, buka menu `⋮` di kanan atas → **Settings** → pilih tema.

## Tim Pengembang

| ID | Nama | Peran |
| --- | --- | --- |
| `DS716B6Y1196` | Muhammad Kevin Alvarel | Data Science Specialist |
| `DS748B6X1943` | Nabila Carrissa Dewi | Data Science Specialist |
| `FS331B6Y0632` | Firzatullah Tri Ardana | AI Full-Stack Developer |
| `FS716B6Y1264` | Muhammad Sahrul Ramadhan | AI Full-Stack Developer |
| `AE716B6Y1265` | Muhammad Sausan Syafiq | AI Engineer |
| `AE265B6Y1203` | Muhammad Mufid Ihsan | AI Engineer |

