import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import panel as pn

pn.extension("tabulator")
import hvplot.pandas
import pandas as pd
import numpy as np
import warnings

warnings.filterwarnings("ignore")

from app.data_loader import load_data

# === Data ===
df = load_data()

if "origin_label" not in df.columns and "origin" in df.columns:
    df["origin_label"] = (
        df["origin"].map({1: "USA", 2: "Europe", 3: "Japan"}).fillna("Unknown")
    )

# Total data untuk referensi yang benar
TOTAL_RECORDS = len(df)

# === Widgets ===

origin_filter = pn.widgets.CheckBoxGroup(
    name="Filter by Origin",
    options=sorted(df["origin_label"].dropna().unique().tolist()),
    value=sorted(df["origin_label"].dropna().unique().tolist()),
    inline=False,
    sizing_mode="stretch_width",
    margin=(5, 10, 5, 10),
    styles={
        "background": "#2b2b2b",
        "border": "1px solid #555",
        "border-radius": "4px",
        "padding": "10px",
        "max-width": "100%",
    },
    stylesheets=[
        """
    .bk-input-group {
        background-color: #2b2b2b !important;
        border: 1px solid #555 !important;
        border-radius: 4px !important;
        padding: 8px !important;
    }
    .bk-input-group label {
        color: #e8e8e8 !important;
        font-size: 13px !important;
        margin: 4px 0 !important;
        padding: 2px 0 !important;
        display: block !important;
    }
    .bk-input-group input[type="checkbox"] {
        margin-right: 8px !important;
        transform: scale(1.1) !important;
    }
    """
    ],
)

bins_slider = pn.widgets.IntSlider(
    name="Histogram Bins",
    start=10,
    end=50,
    value=25,
    step=5,
    sizing_mode="stretch_width",
    margin=(5, 10, 5, 10),
    styles={
        "background": "#2b2b2b",
        "border-radius": "4px",
        "padding": "10px",
        "max-width": "100%",
    },
)

# Default values from dataset
weight_min = int(df["weight"].min())
weight_max = int(df["weight"].max())
year_min = int(df["model_year"].min())
year_max = int(df["model_year"].max())

weight_range = pn.widgets.RangeSlider(
    name="",  # Empty name, akan dibuat custom
    start=weight_min,
    end=weight_max,
    value=(weight_min, weight_max),
    step=100,
    sizing_mode="stretch_width",
    margin=(0, 10, 5, 10),
    show_value=True,
    styles={
        "background": "#2b2b2b",
        "border-radius": "4px",
        "padding": "10px",
        "max-width": "100%",
    },
)

year_range = pn.widgets.RangeSlider(
    name="",  # Empty name, akan dibuat custom
    start=year_min,
    end=year_max,
    value=(year_min, year_max),
    step=1,
    sizing_mode="stretch_width",
    margin=(0, 10, 5, 10),
    show_value=True,
    styles={
        "background": "#2b2b2b",
        "border-radius": "4px",
        "padding": "10px",
        "max-width": "100%",
    },
)


# Dynamic labels untuk range sliders
@pn.depends(weight_range)
def weight_label(weight_val):
    current_min, current_max = weight_val
    is_default = current_min == weight_min and current_max == weight_max
    default_text = " *(Default)*" if is_default else ""
    return pn.pane.Markdown(
        f"**Weight Range (lbs):**{default_text}",
        styles={
            "color": "#e8e8e8",
            "font-size": "13px",
            "margin": "5px 10px -5px 10px",
            "line-height": "1.2",
        },
    )


@pn.depends(year_range)
def year_label(year_val):
    current_min, current_max = year_val
    is_default = current_min == year_min and current_max == year_max
    default_text = " *(Default)*" if is_default else ""
    return pn.pane.Markdown(
        f"**Model Year Range:**{default_text}",
        styles={
            "color": "#e8e8e8",
            "font-size": "13px",
            "margin": "5px 10px -5px 10px",
            "line-height": "1.2",
        },
    )


# === Chart Functions dengan Real-Time Insight ===


@pn.depends(origin_filter, weight_range, year_range, bins_slider)
def create_hist_mpg(origins, weight_rng, year_rng, bins):
    """Histogram MPG distribution dengan insight dinamis"""
    data = load_data()

    # Apply filters
    if origins:
        data = data[data["origin_label"].isin(origins)]
    data = data[(data["weight"] >= weight_rng[0]) & (data["weight"] <= weight_rng[1])]
    data = data[
        (data["model_year"] >= year_rng[0]) & (data["model_year"] <= year_rng[1])
    ]

    if data.empty or "mpg" not in data.columns:
        return pn.pane.Markdown(
            "**Tidak ada data untuk filter yang dipilih. Coba sesuaikan filter.**",
            styles={"padding": "20px", "color": "#ff6b6b"},
        )

    # Statistik
    mean_mpg = data["mpg"].mean()
    median_mpg = data["mpg"].median()
    std_mpg = data["mpg"].std()
    count = len(data)

    # Kategorisasi efisiensi
    high_eff = len(data[data["mpg"] > 30])
    med_eff = len(data[(data["mpg"] >= 20) & (data["mpg"] <= 30)])
    low_eff = len(data[data["mpg"] < 20])

    # Insight sederhana
    insight = f"""
    ### Distribusi MPG - Insight Analisis
    
    **Statistik Deskriptif:**
    - Rata-rata: {mean_mpg:.1f} mpg
    - Median: {median_mpg:.1f} mpg
    - Standar Deviasi: {std_mpg:.1f} mpg
    - Range: {data['mpg'].min():.1f} - {data['mpg'].max():.1f} mpg
    - Jumlah mobil: {count} unit
    
    **Kategori Efisiensi:**
    - High Efficiency (>30 mpg): {high_eff} mobil ({high_eff/count*100:.1f}%)
    - Medium Efficiency (20-30 mpg): {med_eff} mobil ({med_eff/count*100:.1f}%)
    - Low Efficiency (<20 mpg): {low_eff} mobil ({low_eff/count*100:.1f}%)
    
    **Analisis:**
    
    Dari {count} mobil yang dianalisis, rata-rata efisiensi bahan bakar adalah {mean_mpg:.1f} mpg. 
    Artinya, mobil-mobil ini dapat menempuh sekitar {mean_mpg:.1f} mil dengan 1 galon bensin.
    
    Sebagian besar mobil ({med_eff + high_eff} mobil atau {(med_eff + high_eff)/count*100:.1f}%) 
    memiliki efisiensi yang {'baik' if (med_eff + high_eff)/count > 0.7 else 'cukup baik'} (≥20 mpg).
    
    {'Mobil-mobil dari origin yang dipilih cenderung lebih efisien.' if mean_mpg > 25 else 'Ada peluang untuk meningkatkan efisiensi bahan bakar pada segmen ini.'}
    
    **Rekomendasi:**
    
    Untuk konsumen yang peduli efisiensi, disarankan memilih mobil dengan MPG di atas {median_mpg:.0f} mpg.
    Mobil dengan kategori high efficiency (>30 mpg) menawarkan penghematan BBM yang signifikan untuk penggunaan jangka panjang.
    """

    chart = data.hvplot.hist(
        y="mpg",
        bins=bins,
        title=f"Distribusi Miles Per Gallon (MPG) - {count} Mobil (Histogram)",
        xlabel="MPG",
        ylabel="Frequency",
        color="#4a90e2",
        alpha=0.8,
        width=800,
        height=400,
    )

    return pn.Column(
        pn.pane.Markdown(
            insight,
            styles={
                "background": "#2b2b2b",
                "padding": "25px",
                "border-radius": "5px",
                "color": "#e8e8e8",
                "border-left": "4px solid #4a90e2",
            },
        ),
        pn.Spacer(height=15),
        chart,
    )


@pn.depends(origin_filter, weight_range, year_range)
def create_scatter_weight_mpg(origins, weight_rng, year_rng):
    """Scatter plot Weight vs MPG dengan insight dinamis"""
    data = load_data()

    if "origin_label" not in data.columns and "origin" in data.columns:
        data["origin_label"] = (
            data["origin"].map({1: "USA", 2: "Europe", 3: "Japan"}).fillna("Unknown")
        )

    # Apply filters
    if origins:
        data = data[data["origin_label"].isin(origins)]
    data = data[(data["weight"] >= weight_rng[0]) & (data["weight"] <= weight_rng[1])]
    data = data[
        (data["model_year"] >= year_rng[0]) & (data["model_year"] <= year_rng[1])
    ]

    if data.empty:
        return pn.pane.Markdown(
            "**Tidak ada data untuk filter yang dipilih. Coba sesuaikan filter.**",
            styles={"padding": "20px", "color": "#ff6b6b"},
        )

    # Statistik
    corr = data[["weight", "mpg"]].corr().iloc[0, 1]
    count = len(data)
    avg_weight = data["weight"].mean()
    avg_mpg = data["mpg"].mean()

    # Perbandingan lightweight vs heavyweight
    median_weight = data["weight"].median()
    light_data = data[data["weight"] <= median_weight]
    heavy_data = data[data["weight"] > median_weight]

    light_mpg = light_data["mpg"].mean() if len(light_data) > 0 else 0
    heavy_mpg = heavy_data["mpg"].mean() if len(heavy_data) > 0 else 0
    diff_mpg = light_mpg - heavy_mpg

    # Insight sederhana
    corr_label = (
        "sangat kuat"
        if abs(corr) > 0.8
        else "kuat" if abs(corr) > 0.6 else "sedang" if abs(corr) > 0.4 else "lemah"
    )

    insight = f"""
    ### Hubungan Weight vs MPG - Insight Analisis
    
    **Statistik Korelasi:**
    - Korelasi: {corr:.3f} (hubungan negatif {corr_label})
    - Rata-rata berat: {avg_weight:.0f} lbs
    - Rata-rata MPG: {avg_mpg:.1f} mpg
    - Jumlah mobil: {count} unit
    
    **Perbandingan Mobil Ringan vs Berat:**
    - Mobil Ringan (≤{median_weight:.0f} lbs): {light_mpg:.1f} mpg rata-rata
    - Mobil Berat (>{median_weight:.0f} lbs): {heavy_mpg:.1f} mpg rata-rata
    - Selisih efisiensi: {diff_mpg:.1f} mpg ({diff_mpg/heavy_mpg*100:.1f}% lebih hemat)
    
    **Analisis:**
    
    Terdapat hubungan {corr_label} antara berat mobil dan efisiensi bahan bakar. 
    Semakin berat mobil, semakin banyak energi yang dibutuhkan untuk menggerakkannya,
    sehingga konsumsi bahan bakar meningkat.
    
    Dari data yang dianalisis, mobil yang lebih ringan (di bawah {median_weight:.0f} lbs) 
    rata-rata mengkonsumsi {diff_mpg:.1f} mpg lebih sedikit dibanding mobil yang lebih berat.
    Ini menunjukkan bahwa mobil ringan sekitar {diff_mpg/heavy_mpg*100:.0f}% lebih hemat 
    dalam konsumsi bahan bakar.
    
    **Rekomendasi:**
    
    Jika prioritas utama adalah efisiensi bahan bakar, pertimbangkan mobil dengan berat 
    di bawah {median_weight:.0f} lbs. Namun untuk kebutuhan kargo atau perjalanan dengan 
    banyak penumpang, perhitungkan trade-off antara kapasitas dan biaya operasional BBM.
    """

    chart = data.hvplot.scatter(
        x="weight",
        y="mpg",
        by="origin_label",
        title=f"Hubungan Weight vs MPG - {count} Mobil (Scatter Plot)",
        xlabel="Weight (lbs)",
        ylabel="MPG",
        hover_cols=["origin_label", "model_year"],
        legend="top_right",
        width=800,
        height=450,
        size=60,
        alpha=0.7,
    )

    return pn.Column(
        pn.pane.Markdown(
            insight,
            styles={
                "background": "#2b2b2b",
                "padding": "25px",
                "border-radius": "5px",
                "color": "#e8e8e8",
                "border-left": "4px solid #e74c3c",
            },
        ),
        pn.Spacer(height=15),
        chart,
    )


@pn.depends(origin_filter, year_range)
def create_box_plot_origin(origins, year_rng):
    """Box plot MPG by Origin dengan insight dinamis"""
    data = load_data()

    if "origin_label" not in data.columns and "origin" in data.columns:
        data["origin_label"] = (
            data["origin"].map({1: "USA", 2: "Europe", 3: "Japan"}).fillna("Unknown")
        )

    # Apply filters
    if origins:
        data = data[data["origin_label"].isin(origins)]
    data = data[
        (data["model_year"] >= year_rng[0]) & (data["model_year"] <= year_rng[1])
    ]

    if data.empty:
        return pn.pane.Markdown(
            "**Tidak ada data untuk filter yang dipilih.**",
            styles={"padding": "20px", "color": "#ff6b6b"},
        )

    chart = data.hvplot.box(
        y="mpg",
        by="origin_label",
        title=f"Perbandingan MPG Berdasarkan Origin (Box Plot)",
        ylabel="MPG",
        xlabel="Origin",
        width=800,
        height=400,
        legend=False,
        color="origin_label",
        cmap="Category10",
    )

    return chart


@pn.depends(origin_filter, year_range)
def create_bar_charts_origin(origins, year_rng):
    """Bar charts untuk comparison by origin dengan insight"""
    data = load_data()

    if "origin_label" not in data.columns and "origin" in data.columns:
        data["origin_label"] = (
            data["origin"].map({1: "USA", 2: "Europe", 3: "Japan"}).fillna("Unknown")
        )

    # Apply filters
    if origins:
        data = data[data["origin_label"].isin(origins)]
    data = data[
        (data["model_year"] >= year_rng[0]) & (data["model_year"] <= year_rng[1])
    ]

    if data.empty:
        return pn.pane.Markdown(
            "**Tidak ada data untuk filter yang dipilih.**",
            styles={"padding": "20px", "color": "#ff6b6b"},
        )

    avg_data = (
        data.groupby("origin_label")[["mpg", "weight", "horsepower"]]
        .mean()
        .reset_index()
    )

    # Statistik per origin
    stats_list = []
    for _, row in avg_data.iterrows():
        efficiency = (
            "Excellent"
            if row["mpg"] > 28
            else "Good" if row["mpg"] > 22 else "Moderate"
        )
        stats_list.append(
            f"**{row['origin_label']}** ({efficiency}): {row['mpg']:.1f} mpg | {row['weight']:.0f} lbs | {row['horsepower']:.0f} hp"
        )

    stats_text = "\n".join([f"- {s}" for s in stats_list])

    # Analisis terbaik
    best_origin = avg_data.loc[avg_data["mpg"].idxmax(), "origin_label"]
    best_mpg = avg_data["mpg"].max()
    worst_origin = avg_data.loc[avg_data["mpg"].idxmin(), "origin_label"]
    worst_mpg = avg_data["mpg"].min()
    gap = best_mpg - worst_mpg

    insight = f"""
### Perbedaan Berdasarkan Origin - Insight Analisis

**Perbandingan Antar Origin:**

{stats_text}

**Analisis Utama:**
- Paling Efisien: {best_origin} dengan {best_mpg:.1f} mpg
- Kurang Efisien: {worst_origin} dengan {worst_mpg:.1f} mpg
- Selisih: {gap:.1f} mpg ({gap/worst_mpg*100:.1f}% lebih efisien)

**Interpretasi:**

Mobil dari {best_origin} memiliki efisiensi bahan bakar tertinggi dengan rata-rata {best_mpg:.1f} mpg, 
sementara mobil dari {worst_origin} memiliki efisiensi lebih rendah di {worst_mpg:.1f} mpg.

Perbedaan ini terjadi karena filosofi desain yang berbeda antar negara:

- **Japan**: Fokus pada efisiensi dan lightweight design. Menggunakan mesin lebih kecil 
  dan material lebih ringan untuk memaksimalkan efisiensi bahan bakar.

- **USA**: Fokus pada power dan kenyamanan. Menggunakan mesin lebih besar dan konstruksi 
  lebih berat untuk memberikan tenaga dan kapasitas yang lebih besar.

- **Europe**: Menyeimbangkan antara efisiensi dan performa. Design yang mengombinasikan 
  teknologi efisien dengan performa yang tetap responsif.

**Rekomendasi:**
- Untuk efisiensi maksimal: Pilih mobil dari {best_origin}
- Untuk power dan kapasitas: Mobil {worst_origin} lebih sesuai
- Untuk keseimbangan: Pertimbangkan mobil Europe
"""

    bar_mpg = avg_data.hvplot.bar(
        x="origin_label",
        y="mpg",
        title="Rata-rata MPG by Origin (Bar Chart)",
        xlabel="Origin",
        ylabel="Average MPG",
        color="#2ecc71",
        width=390,
        height=320,
    )

    bar_weight = avg_data.hvplot.bar(
        x="origin_label",
        y="weight",
        title="Rata-rata Weight by Origin (Bar Chart)",
        xlabel="Origin",
        ylabel="Average Weight (lbs)",
        color="#e74c3c",
        width=390,
        height=320,
    )

    return pn.Column(
        pn.pane.Markdown(
            insight,
            styles={
                "background": "#2b2b2b",
                "padding": "25px",
                "border-radius": "5px",
                "color": "#e8e8e8",
                "border-left": "4px solid #2ecc71",
            },
        ),
        pn.Spacer(height=15),
        pn.Row(bar_mpg, pn.Spacer(width=20), bar_weight),
    )


# === Page Creation Functions ===


def CreateIntroPage():
    """Introduction page dengan informasi dashboard"""
    intro_text = """
    # Auto MPG Dashboard
    ## Analisis Interaktif Dataset Auto MPG
    
    ---
    
    ### Tentang Dashboard
    
    Dashboard ini dirancang untuk menganalisis dataset Auto MPG yang berisi informasi 
    tentang efisiensi bahan bakar mobil dari berbagai negara (USA, Europe, Japan) 
    pada periode 1970-1982.
    
    Dengan dashboard ini, Anda dapat melihat pola efisiensi bahan bakar, hubungan antara 
    berat mobil dengan konsumsi BBM, dan perbedaan karakteristik mobil dari berbagai negara.
    
    ---
    
    ### Pertanyaan Analisis Utama
    
    Dashboard ini menjawab 3 pertanyaan penting:
    
    **1. Bagaimana distribusi nilai MPG pada seluruh mobil?**
    - Melihat pola efisiensi bahan bakar
    - Kategori mobil efisien vs boros
    
    **2. Bagaimana hubungan antara Weight dan MPG?**
    - Apakah mobil berat lebih boros?
    - Seberapa besar pengaruh berat terhadap konsumsi BBM?
    
    **3. Apakah ada perbedaan karakteristik mobil berdasarkan Origin?**
    - Perbandingan mobil USA vs Europe vs Japan
    - Filosofi desain setiap negara
    
    ---
    
    ### Fitur Dashboard
    
    - 4 Widget Interaktif untuk filter data secara real-time
    - Insight Dinamis yang berubah sesuai filter yang dipilih
    - 5 Visualisasi berbeda (histogram, scatter plot, box plot, bar chart, table)
    - Penjelasan sederhana yang mudah dipahami
    - Dark theme untuk kenyamanan visual
    
    ---
    
    ### Dataset
    
    - **Source**: UCI Machine Learning Repository
    - **Total Records**: {TOTAL_RECORDS} mobil
    - **Periode**: 1970-1982 (13 tahun)
    - **Features**: MPG, Cylinders, Displacement, Horsepower, Weight, Acceleration, Model Year, Origin
    - **Status**: Dataset sudah dibersihkan (clean data)
    
    ---
    
    ### Cara Menggunakan
    
    1. Gunakan sidebar untuk navigasi antar halaman
    2. Atur widget di sidebar untuk filter data yang ingin dianalisis
    3. Lihat insight yang otomatis berubah sesuai filter Anda
    4. Eksplorasi kombinasi filter berbeda untuk menemukan pola menarik
    
    ---
    
    Selamat mengeksplorasi data! Gunakan menu navigasi di sebelah kiri untuk memulai analisis.
    """
    return pn.Column(
        pn.pane.Markdown(
            intro_text,
            styles={
                "padding": "30px",
                "background": "#2b2b2b",
                "border-radius": "5px",
                "color": "#e8e8e8",
                "line-height": "1.6",
            },
        ),
        align="start",
        sizing_mode="stretch_width",
    )


def CreateDatasetPage():
    """Dataset explorer page dengan tabel interaktif"""

    @pn.depends(origin_filter, weight_range, year_range)
    def show_table(origins, weight_rng, year_rng):
        data = load_data()
        if "origin_label" not in data.columns and "origin" in data.columns:
            data["origin_label"] = (
                data["origin"]
                .map({1: "USA", 2: "Europe", 3: "Japan"})
                .fillna("Unknown")
            )

        # Apply filters
        if origins:
            data = data[data["origin_label"].isin(origins)]
        data = data[
            (data["weight"] >= weight_rng[0]) & (data["weight"] <= weight_rng[1])
        ]
        data = data[
            (data["model_year"] >= year_rng[0]) & (data["model_year"] <= year_rng[1])
        ]

        info_text = f"""
        ### Dataset Explorer
        
        **Jumlah mobil yang ditampilkan**: {len(data)} dari {TOTAL_RECORDS} total mobil
        
        Tabel di bawah menampilkan data mobil yang sesuai dengan filter yang Anda pilih.
        Gunakan widget di sidebar untuk menyaring data berdasarkan origin, berat, dan tahun model.
        """

        table = pn.widgets.Tabulator(
            data,
            pagination="remote",
            page_size=20,
            height=500,
            sizing_mode="stretch_width",
            theme="midnight",
        )

        return pn.Column(
            pn.pane.Markdown(
                info_text,
                styles={
                    "background": "#2b2b2b",
                    "padding": "20px",
                    "border-radius": "5px",
                    "color": "#e8e8e8",
                },
            ),
            pn.Spacer(height=10),
            table,
        )

    return pn.Column(show_table, align="start", sizing_mode="stretch_width")


def CreateQuestion1Page():
    """Pertanyaan 1: Distribusi MPG"""

    intro = """
    ## Pertanyaan 1: Bagaimana distribusi nilai MPG pada seluruh mobil?
    
    **Tujuan**: Memahami pola efisiensi bahan bakar pada dataset mobil ini.
    
    Histogram di bawah menunjukkan seberapa sering nilai MPG tertentu muncul dalam dataset.
    Insight akan berubah secara otomatis sesuai filter yang Anda pilih di sidebar.
    """

    return pn.Column(
        pn.pane.Markdown(
            intro,
            styles={
                "background": "#2b2b2b",
                "padding": "20px",
                "border-radius": "5px",
                "color": "#e8e8e8",
            },
        ),
        pn.Spacer(height=15),
        create_hist_mpg,
        align="start",
        sizing_mode="stretch_width",
    )


def CreateQuestion2Page():
    """Pertanyaan 2: Hubungan Weight vs MPG"""

    intro = """
    ## Pertanyaan 2: Bagaimana hubungan antara Weight dan MPG?
    
    **Tujuan**: Melihat apakah ada hubungan antara berat mobil dengan efisiensi bahan bakar.
    
    Scatter plot di bawah menunjukkan setiap mobil sebagai titik, dengan posisi berdasarkan berat (sumbu X) 
    dan MPG (sumbu Y). Warna menunjukkan negara asal mobil.
    """

    return pn.Column(
        pn.pane.Markdown(
            intro,
            styles={
                "background": "#2b2b2b",
                "padding": "20px",
                "border-radius": "5px",
                "color": "#e8e8e8",
            },
        ),
        pn.Spacer(height=15),
        create_scatter_weight_mpg,
        align="start",
        sizing_mode="stretch_width",
    )


def CreateQuestion3Page():
    """Pertanyaan 3: Perbedaan berdasarkan Origin"""

    intro = """
    ## Pertanyaan 3: Apakah ada perbedaan karakteristik mobil berdasarkan Origin?
    
    **Tujuan**: Membandingkan karakteristik mobil dari USA, Europe, dan Japan.
    
    Visualisasi di bawah menunjukkan perbandingan MPG, berat, dan horsepower antar negara asal mobil.
    """

    return pn.Column(
        pn.pane.Markdown(
            intro,
            styles={
                "background": "#2b2b2b",
                "padding": "20px",
                "border-radius": "5px",
                "color": "#e8e8e8",
            },
        ),
        pn.Spacer(height=15),
        create_box_plot_origin,
        pn.Spacer(height=15),
        create_bar_charts_origin,
        align="start",
        sizing_mode="stretch_width",
    )


# === Navigation Setup ===

# Mapping pages
page_mapping = {
    "intro": CreateIntroPage(),
    "dataset": CreateDatasetPage(),
    "q1": CreateQuestion1Page(),
    "q2": CreateQuestion2Page(),
    "q3": CreateQuestion3Page(),
}

# Main area untuk display
main_area = pn.Column(page_mapping["intro"], sizing_mode="stretch_width")

# Navigation buttons dengan icon profesional (Tabler Icons)
btn_intro = pn.widgets.Button(
    name="Introduction",
    button_type="warning",
    icon="file-info",
    sizing_mode="stretch_width",
    margin=(0, 0, 3, 0),
    styles={
        "font-size": "13px",
        "text-align": "left",
        "padding": "6px 10px",
        "min-height": "32px",
        "max-width": "100%",
    },
)
btn_dataset = pn.widgets.Button(
    name="Dataset",
    button_type="warning",
    icon="clipboard-data",
    sizing_mode="stretch_width",
    margin=(0, 0, 3, 0),
    styles={
        "font-size": "13px",
        "text-align": "left",
        "padding": "6px 10px",
        "min-height": "32px",
        "max-width": "100%",
    },
)
btn_q1 = pn.widgets.Button(
    name="Distribution",
    button_type="warning",
    icon="chart-histogram",
    sizing_mode="stretch_width",
    margin=(0, 0, 3, 0),
    styles={
        "font-size": "13px",
        "text-align": "left",
        "padding": "6px 10px",
        "min-height": "32px",
        "max-width": "100%",
    },
)
btn_q2 = pn.widgets.Button(
    name="Relationship",
    button_type="warning",
    icon="chart-dots",
    sizing_mode="stretch_width",
    margin=(0, 0, 3, 0),
    styles={
        "font-size": "13px",
        "text-align": "left",
        "padding": "6px 10px",
        "min-height": "32px",
        "max-width": "100%",
    },
)
btn_q3 = pn.widgets.Button(
    name="Origin Comparison",
    button_type="warning",
    icon="chart-bar",
    sizing_mode="stretch_width",
    margin=(0, 0, 3, 0),
    styles={
        "font-size": "13px",
        "text-align": "left",
        "padding": "6px 10px",
        "min-height": "32px",
        "max-width": "100%",
    },
)


# Callback function untuk page switching
def show_page(page_key):
    main_area.clear()
    main_area.append(page_mapping[page_key])


btn_intro.on_click(lambda event: show_page("intro"))
btn_dataset.on_click(lambda event: show_page("dataset"))
btn_q1.on_click(lambda event: show_page("q1"))
btn_q2.on_click(lambda event: show_page("q2"))
btn_q3.on_click(lambda event: show_page("q3"))

# === Sidebar Layout ===
sidebar = pn.Column(
    pn.pane.Markdown(
        "## Auto MPG Dashboard",
        styles={
            "text-align": "center",
            "color": "#f0a500",
            "font-weight": "bold",
            "font-size": "15px",
            "margin": "0 0 12px 0",
            "padding": "0",
        },
    ),
    pn.pane.Markdown(
        "### Pages",
        styles={
            "color": "#e8e8e8",
            "font-weight": "600",
            "font-size": "12px",
            "margin": "0 0 6px 0",
        },
    ),
    btn_intro,
    btn_dataset,
    btn_q1,
    btn_q2,
    btn_q3,
    pn.layout.Divider(margin=(15, 0)),
    pn.pane.Markdown(
        "### Controls",
        styles={
            "color": "#e8e8e8",
            "font-weight": "600",
            "font-size": "12px",
            "margin": "0 0 8px 0",
        },
    ),
    pn.pane.Markdown(
        f"""
**Filter Options:**

Filter data secara real-time menggunakan widget di bawah. Insight akan berubah otomatis sesuai pilihan Anda.
""",
        styles={
            "background": "#2b2b2b",
            "padding": "10px",
            "border-radius": "4px",
            "color": "#cccccc",
            "font-size": "10px",
            "line-height": "1.4",
            "margin": "0 0 15px 0",
        },
    ),
    origin_filter,
    pn.Spacer(height=12),
    bins_slider,
    pn.Spacer(height=15),
    weight_label,
    weight_range,
    pn.Spacer(height=15),
    year_label,
    year_range,
    sizing_mode="stretch_width",
    styles={
        "padding": "20px",
        "background": "#1a1a1a",
        "max-width": "100%",
        "overflow": "hidden",
    },
)

# === Bootstrap Template dengan Dark Theme ===
template = pn.template.BootstrapTemplate(
    title="Auto MPG Dashboard",
    sidebar=[sidebar],
    main=[main_area],
    header_background="#1a1a1a",
    theme=pn.template.DarkTheme,
    sidebar_width=280,
    busy_indicator=None,
)

# Servable
template.servable()
