# 🚗 Auto MPG Interactive Dashboard

> **Dashboard analisis interaktif untuk dataset Auto MPG menggunakan Python Panel & hvPlot**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Panel](https://img.shields.io/badge/Panel-Framework-orange.svg)](https://panel.holoviz.org)
[![hvPlot](https://img.shields.io/badge/hvPlot-Visualization-green.svg)](https://hvplot.holoviz.org)

---

## 👥 Tim Pengembang

**Kelompok 1 ESSENTIAL**  
**Divisi**: Junior Data Scientist

### Anggota Tim:

1. **Salesha Abhel Angresia**
2. **Tanissa Shalsadilla**
3. **Fathya Febriani Dwitami Mulyana**
4. **Susan Putri Novelia**
5. **Muhammad Fadhil Zurani**
6. **Muhammad Salman Azizi**

---

## 📋 Deskripsi Project

Dashboard interaktif berbasis web yang dibangun menggunakan **Python Panel** dan **hvPlot** untuk menganalisis dataset Auto MPG (1970-1982). Dashboard ini menyediakan insight mendalam tentang efisiensi bahan bakar mobil dan karakteristik kendaraan berdasarkan negara asal.

### 🎯 Tujuan Analisis

Dashboard ini dirancang untuk menjawab **3 pertanyaan bisnis utama**:

1. **📊 Distribusi Efisiensi**: Bagaimana pola distribusi MPG pada dataset mobil?
2. **⚖️ Hubungan Berat vs Efisiensi**: Apakah ada korelasi antara berat mobil dan konsumsi BBM?
3. **🌍 Perbandingan Regional**: Bagaimana karakteristik mobil berbeda berdasarkan negara asal?

---

## ✨ Fitur Dashboard

### 🎛️ Widget Interaktif (4 Widget)

- **☑️ CheckBoxGroup**: Filter berdasarkan origin (USA/Europe/Japan)
- **📏 RangeSlider (Weight)**: Filter rentang berat mobil (1613-5140 lbs)
- **📅 RangeSlider (Year)**: Filter periode tahun model (1970-1982)
- **📊 IntSlider**: Kontrol jumlah bins histogram (10-50)

### 📈 Visualisasi Data

- **Histogram**: Distribusi MPG dengan bins dinamis
- **Scatter Plot**: Hubungan Weight vs MPG (colored by origin)
- **Box Plot**: Perbandingan distribusi MPG antar origin
- **Bar Chart**: Rata-rata karakteristik per negara
- **Tabulator Table**: Eksplorasi data interaktif dengan pagination

### 🧠 Dynamic Insights

- **Real-time analysis**: Insight berubah otomatis sesuai filter
- **Statistical summary**: Mean, median, std deviation, range
- **Correlation analysis**: Korelasi strength dan interpretasi
- **Business recommendations**: Actionable insights untuk consumers

---

## 🛠️ Tech Stack

| Kategori            | Technology                 |
| ------------------- | -------------------------- |
| **Framework**       | Python Panel (Bokeh-based) |
| **Visualization**   | hvPlot, HoloViews          |
| **Data Processing** | Pandas, NumPy              |
| **UI Components**   | Panel Widgets, Tabulator   |
| **Configuration**   | python-dotenv              |
| **Theme**           | Dark Bootstrap Template    |

---

## 📁 Struktur Project

```
Essential 1 Dashboard/
├── 📄 README.md                    # Dokumentasi project
├── � requirements.txt             # Python dependencies
├── 📄 LAPORAN_KOMPONEN_B2.md      # Laporan komprehensif
├── � .env                        # Environment configuration
├── 📄 .gitignore                  # Git ignore rules
├── � .venv/                      # Virtual environment
├── 📂 app/
│   ├── 📄 __init__.py
│   ├── � main.py                 # 🚀 Entry point dashboard
│   └── 📄 data_loader.py          # Data loading utilities
├── 📂 data/
│   ├── 📄 auto_mpg_clean.csv      # ✅ Clean dataset (production)
│   └── � auto_mpg_raw.csv        # 📥 Raw dataset (backup)
└── 📂 notebooks/
    └── 📄 exploration.ipynb       # 🔍 Data exploration
```

---

## 🚀 Quick Start Guide

### Langkah 1: Clone Repository

```bash
# Clone repository
git clone <your-repository-url>
cd "Essential 1 Dashboard"
```

### Langkah 2: Setup Python Environment

```bash
# Pastikan Python 3.9+ terinstall
python --version

# Buat virtual environment
python -m venv .venv
```

### Langkah 3: Aktivasi Environment

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
.venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Langkah 4: Install Dependencies

```bash
# Install semua package yang diperlukan
pip install -r requirements.txt
```

### Langkah 5: Jalankan Dashboard

```bash
# Start dashboard server
panel serve app/main.py --autoreload --show --port 5006
```

### Langkah 6: Akses Dashboard

Dashboard akan terbuka otomatis di browser:

```
🌐 http://localhost:5006
```

---

## 🎮 Cara Menggunakan Dashboard

### 1. **Navigation**

- Gunakan sidebar kiri untuk berpindah antar halaman
- **Introduction**: Overview dashboard dan dataset
- **Dataset**: Tabel data interaktif dengan filtering
- **Distribution**: Analisis distribusi MPG
- **Relationship**: Analisis korelasi Weight vs MPG
- **Origin Comparison**: Perbandingan antar negara

### 2. **Interactive Filtering**

- **Origin Filter**: Pilih negara yang ingin dianalisis
- **Weight Range**: Sesuaikan rentang berat mobil
- **Year Range**: Filter berdasarkan periode tahun
- **Histogram Bins**: Atur granularitas distribusi

### 3. **Real-time Insights**

- Setiap perubahan filter akan mengupdate insight secara otomatis
- Perhatikan statistical summary yang berubah dinamis
- Baca rekomendasi bisnis di setiap visualisasi

---

## 📊 Key Insights dari Dataset

### 🎯 Temuan Utama

| Metric                  | Value      | Insight                          |
| ----------------------- | ---------- | -------------------------------- |
| **Total Mobil**         | 398 unit   | Dataset comprehensive (13 tahun) |
| **Rata-rata MPG**       | 23.4 mpg   | Efisiensi moderate era 1970-1982 |
| **Korelasi Weight-MPG** | -0.832     | Hubungan negatif sangat kuat     |
| **Range MPG**           | 9.0 - 46.6 | Variasi efisiensi sangat lebar   |

### 🌍 Perbandingan Regional

| Origin        | Avg MPG  | Avg Weight | Karakteristik    |
| ------------- | -------- | ---------- | ---------------- |
| **🇯🇵 Japan**  | 30.5 mpg | 2,221 lbs  | Efisien & Ringan |
| **🇪🇺 Europe** | 27.9 mpg | 2,423 lbs  | Balanced Design  |
| **🇺🇸 USA**    | 20.1 mpg | 3,362 lbs  | Power & Comfort  |

---

## � Troubleshooting

### Error: "Module not found"

```bash
# Pastikan virtual environment aktif
pip install -r requirements.txt
```

### Error: "Port already in use"

```bash
# Gunakan port lain
panel serve app/main.py --port 5007
```

### Error: "Data file not found"

```bash
# Pastikan file CSV ada di folder data/
ls data/
```

---

## 🤝 Kontribusi

Kami menerima kontribusi untuk pengembangan dashboard ini:

1. **Fork** repository ini
2. **Buat branch** baru (`git checkout -b feature/improvement`)
3. **Commit** perubahan (`git commit -m 'Add new feature'`)
4. **Push** ke branch (`git push origin feature/improvement`)
5. **Create Pull Request**

---

## 📄 License

Project ini menggunakan **MIT License** - bebas digunakan untuk tujuan pembelajaran dan pengembangan.

---

## � Kontak

Untuk pertanyaan atau feedback terkait dashboard ini, silakan hubungi tim **Kelompok 1 ESSENTIAL** melalui repository issues atau contact person yang tersedia.

---

<div align="center">

**🎉 Happy Data Exploring! 🎉**

_Dibuat dengan ❤️ oleh Tim Kelompok 1 ESSENTIAL_

</div>
