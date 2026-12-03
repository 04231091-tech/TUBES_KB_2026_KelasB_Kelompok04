import streamlit as st
import pandas as pd

# Konfigurasi Halaman
st.set_page_config(
    page_title="Gas Turbine Emission Prediction - Kelompok 04",
    page_icon="⚡",
    layout="wide"
)

# --- CUSTOM CSS (TEMA DASHBOARD TEAL & CLEAN WHITE) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Header transparan agar menyatu dengan background */
    [data-testid="stHeader"] {
        background-color: transparent;
    }

    /* Latar belakang utama (soft ice blue) */
    [data-testid="stAppViewContainer"] {
        background-color: #EBF7FA;
    }

    /* Kontainer konten utama (kartu putih membulat) */
    .main .block-container,
    [data-testid="stMainBlockContainer"] {
        background-color: #FFFFFF;
        border-radius: 24px;
        padding: 2.2rem 2.5rem;
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 24px rgba(29, 154, 142, 0.08);
        color: #1E293B;
    }

    /* Pastikan teks di konten utama tetap gelap (aman di Dark/Light Mode) */
    .main p, .main li, .main span,
    [data-testid="stMainBlockContainer"] p,
    [data-testid="stMainBlockContainer"] li {
        color: #334155;
    }

    /* Warna judul utama */
    h1, h2, h3 {
        color: #1E293B !important;
        font-weight: 700 !important;
    }

    /* Sidebar hijau teal */
    [data-testid="stSidebar"] {
        background-color: #1D9A8E;
        padding-top: 1rem;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label {
        color: #FFFFFF !important;
    }

    /* Hilangkan bulatan default radio button di sidebar */
    [data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
        display: none;
    }

    /* Gaya menu navigasi sidebar */
    [data-testid="stSidebar"] div[role="radiogroup"] label {
        padding: 10px 18px;
        border-radius: 25px;
        margin-bottom: 6px;
        transition: all 0.2s ease;
        cursor: pointer;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background-color: rgba(255, 255, 255, 0.15);
    }

    /* Menu aktif menjadi pil putih dengan teks gelap */
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
        background-color: #FFFFFF !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
        color: #1E293B !important;
        font-weight: 700 !important;
    }

    /* Kartu Metrik (st.metric) bergaya pastel */
    [data-testid="stMetric"] {
        background-color: #F0F9FA;
        padding: 16px 20px;
        border-radius: 16px;
        border: 1px solid #D6EEF2;
    }
    [data-testid="stMetricLabel"] p {
        color: #475569 !important;
        font-weight: 600;
    }
    [data-testid="stMetricValue"] {
        color: #1D9A8E !important;
        font-weight: 700;
    }

    /* Tombol bergaya pil teal */
    .stButton > button {
        background-color: #1D9A8E;
        color: #FFFFFF;
        border-radius: 20px;
        border: none;
        padding: 0.5rem 1.4rem;
        font-weight: 600;
    }
    .stButton > button:hover {
        background-color: #157A70;
        color: #FFFFFF;
    }
</style>
""", unsafe_allow_html=True)

# Load Dataset (dengan cache agar ringan)
@st.cache_data
def load_data():
    return pd.read_csv("data_turbin.csv")

df = load_data()

# --- SIDEBAR NAVIGASI (8 MENU SESUAI PANDUAN) ---
st.sidebar.title("⚡ Gas Turbine AI")
st.sidebar.caption("Tugas Besar Kecerdasan Buatan — Kelompok 04")

menu = st.sidebar.radio(
    "Pilih Halaman:",
    [
        "1. Overview",
        "2. Dataset Explorer",
        "3. GA Optimization",
        "4. PSO Optimization",
        "5. Neural Network",
        "6. Fuzzy Inference",
        "7. Prediction / Simulation",
        "8. Model Comparison"
    ]
)

st.sidebar.markdown("""
<div style="
    background-color: rgba(255, 255, 255, 0.14);
    border-radius: 18px;
    padding: 16px;
    margin-top: 20px;
    color: white;
">
    <div style="font-weight: 700; font-size: 15px; margin-bottom: 6px; color: #FFFFFF;">
        Progres Minggu 14
    </div>
    <div style="font-size: 12px; opacity: 0.92; margin-bottom: 12px; line-height: 1.4; color: #FFFFFF;">
        GA, PSO & 4 Model Pembanding aktif. Menu Fuzzy & Simulasi menyusul di W15.
    </div>
    <div style="
        background-color: #FDE068;
        color: #1E293B;
        text-align: center;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 12px;
    ">
        Kelompok 04 • ITK
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 1. OVERVIEW
# ==========================================
if menu == "1. Overview":
    st.title("Prediksi Emisi Gas Turbin (CO & NOx)")
    st.subheader("Pendekatan Hybrid: Genetic Algorithm, PSO, Neural Network & Fuzzy Logic")
    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Informasi Proyek")
        st.write(
            "**Topik:** Prediksi emisi karbon monoksida (CO) dan nitrogen oksida (NOx) "
            "pada pembangkit listrik turbin gas berdasarkan 9 parameter sensor operasional."
        )
        st.write(
            "**Sumber Dataset:** UCI Machine Learning Repository — *Gas Turbine CO and NOx Emission Data Set* "
            "(digabungkan dari periode 2011–2015)."
        )
        st.write(
            "**Tujuan:** Mengoptimalkan seleksi fitur sensor menggunakan GA, melakukan *tuning hyperparameter* "
            "Neural Network menggunakan PSO, serta memberikan klasifikasi/keputusan tingkat emisi menggunakan Fuzzy Inference."
        )

    with col2:
        st.markdown("### Anggota Kelompok 04")
        st.markdown(
            """
- **Anggota 1:** AZKA BRAMANTYO FATHORIQ ALGIFARI (NIM 04241015)
- **Anggota 2:** ABDUL KAHFI (NIM 04231001)
- **Anggota 3:** DAFA VIERI RISKY FITRAH (NIM 04231016)
- **Anggota 4:** YOGI LAMBANG PRATAMA (NIM 04231091)
            """
        )

    st.divider()
    st.markdown("### Diagram Alur Sistem")
    st.code(
        "Dataset UCI (9 Sensor) ──► EDA & Preprocessing ──► GA (Seleksi Fitur) "
        "──► PSO (Tuning NN) ──► Neural Network (Prediksi CO & NOx) "
        "──► Fuzzy Inference (Keputusan Tingkat Emisi)",
        language="text"
    )

# ==========================================
# 2. DATASET EXPLORER (W12)
# ==========================================
elif menu == "2. Dataset Explorer":
    st.title("Dataset Explorer (Progres Minggu 12)")

    c1, c2, c3 = st.columns(3)
    c1.metric("Jumlah Baris (Sampel)", f"{df.shape[0]:,}")
    c2.metric("Jumlah Kolom", df.shape[1])
    c3.metric("Total Missing Values", int(df.isnull().sum().sum()))

    st.subheader("1. Pratinjau Dataset (10 Baris Pertama)")
    st.dataframe(df.head(10), use_container_width=True)

    col_stat, col_null = st.columns([2, 1])
    with col_stat:
        st.subheader("2. Statistik Deskriptif")
        st.dataframe(df.describe(), use_container_width=True)
    with col_null:
        st.subheader("3. Cek Missing Values")
        null_df = pd.DataFrame({
            "Kolom": df.columns,
            "Missing Values": df.isnull().sum().values
        })
        st.dataframe(null_df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("4. Distribusi Target & Korelasi Fitur")
    col_img1, col_img2 = st.columns(2)
    with col_img1:
        st.image(
            "W12_EDA_BASELINE_NN_KEL4/distribusi_emisi_(NOX&CO).png",
            caption="Distribusi Emisi Gas Turbin (CO & NOx)",
            use_container_width=True
        )
    with col_img2:
        st.image(
            "W12_EDA_BASELINE_NN_KEL4/matriks_korelasi sensor dan terget emisi.png",
            caption="Matriks Korelasi Sensor dan Target Emisi",
            use_container_width=True
        )

# ==========================================
# 3. GA OPTIMIZATION (W13)
# ==========================================
elif menu == "3. GA Optimization":
    st.title("Genetic Algorithm (GA) Feature Selection (Progres Minggu 13)")

    st.markdown("### 1. Representasi Kromosom & Fungsi Fitness")
    col_info1, col_info2 = st.columns(2)
    with col_info1:
        st.info(
            "**Representasi Kromosom:** Biner 9-bit (mewakili 9 sensor: `AT, AP, AH, AFDP, GTEP, TIT, TAT, TEY, CDP`). "
            "Nilai `1` berarti fitur dipilih, `0` berarti dieliminasi."
        )
    with col_info2:
        st.info(
            "**Fungsi Fitness:** Meminimalkan *Validation MSE* sekaligus memberi penalti jumlah fitur "
            "agar menghasilkan subset sensor paling ringkas dan akurat (dievaluasi di Validation Set, bebas kebocoran Test Set)."
        )

    st.subheader("2. Ringkasan Fitur Terpilih (Seed Terbaik: 91)")
    col_ga1, col_ga2, col_ga3 = st.columns(3)
    col_ga1.metric("Fitur Awal (Baseline)", "9 Sensor")
    col_ga2.metric("Fitur Terpilih (GA)", "7 Sensor", delta="-2 Sensor")
    col_ga3.metric("Sensor Dieliminasi", "TEY, CDP")

    st.divider()
    st.subheader("3. Kurva Konvergensi Fitness GA")
    st.image(
        "W13_GA_FEATURE_SELECTION_KEL4/ga_convergence.png",
        caption="Kurva Konvergensi Fitness GA (Best Fitness vs Average Fitness)",
        use_container_width=True
    )

    st.divider()
    st.subheader("4. Hasil Eksperimen Multi-Seed (4 Seed NIM Kelompok)")
    df_seeds = pd.DataFrame({
        "Seed": [15, 1, 16, 91],
        "Jumlah Fitur": [6, 7, 6, 7],
        "Fitur Terpilih": [
            "AT, AP, AFDP, TIT, TAT, CDP",
            "AT, AH, AFDP, TIT, TAT, TEY, CDP",
            "AT, AH, AFDP, TIT, TAT, TEY",
            "AT, AP, AH, AFDP, GTEP, TIT, TAT"
        ],
        "Best Fitness": [0.79717, 0.80914, 0.80782, 0.80971],
        "Val MSE": [0.24778, 0.22810, 0.23123, 0.22724]
    })
    st.dataframe(df_seeds, use_container_width=True, hide_index=True)

# ==========================================
# 4. PSO OPTIMIZATION (W14)
# ==========================================
elif menu == "4. PSO Optimization":
    st.title("Particle Swarm Optimization (PSO) — Tuning Hyperparameter")
    st.write(
        "Optimasi *hyperparameter* Neural Network (jumlah neuron, *learning rate*, dan *batch size*) "
        "menggunakan algoritma PSO dengan evaluasi pada *Validation Set* (Seed 91)."
    )

    st.subheader("1. Search Space & Parameter PSO")
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.info(
            "**Search Space Hyperparameter:**\n"
            "* Neuron Layer 1: `32 – 128`\n"
            "* Neuron Layer 2: `16 – 64`\n"
            "* Learning Rate: `0.0005 – 0.0100`\n"
            "* Batch Size: `32 – 128`"
        )
    with col_s2:
        st.info(
            "**Konfigurasi PSO:**\n"
            "* Jumlah Partikel: `8`\n"
            "* Jumlah Iterasi: `10`\n"
            "* Inersia ($w$): `0.7`, Kognitif ($c_1$): `1.5`, Sosial ($c_2$): `1.5`"
        )

    st.subheader("2. Hyperparameter Terbaik Hasil PSO")
    df_pso_params = pd.DataFrame({
        "Skenario Model": ["PSO + NN (9 Fitur)", "GA + PSO + NN (7 Fitur)"],
        "Neuron Layer 1": [110, 65],
        "Neuron Layer 2": [47, 36],
        "Learning Rate": [0.00305, 0.00679],
        "Batch Size": [117, 89]
    })
    st.dataframe(df_pso_params, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("3. Kurva Konvergensi gbest PSO")
    st.image(
        "W14_PSO_TUNING_KEL/pso_convergence.png",
        caption="Kurva Konvergensi Best Validation MSE (gbest) per Iterasi",
        use_container_width=True
    )

# ==========================================
# 5. NEURAL NETWORK (W12)
# ==========================================
elif menu == "5. Neural Network":
    st.title("Baseline Neural Network (Progres Minggu 12)")

    st.subheader("1. Arsitektur Model Baseline")
    st.code(
        "Input Layer (9 Fitur Sensor)\n"
        "  └── Dense(64, activation='relu')\n"
        "  └── Dense(32, activation='relu')\n"
        "  └── Dense(16, activation='relu')\n"
        "  └── Output Layer: Dense(2, activation='linear') -> [CO, NOx]",
        language="text"
    )

    st.subheader("2. Metrik Pengujian Baseline NN")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("CO RMSE", "1.1451")
    m2.metric("CO R²", "0.7588")
    m3.metric("NOx RMSE", "4.1992")
    m4.metric("NOx R²", "0.8669")

    st.divider()
    st.subheader("3. Kurva Training & Validation Loss")
    st.image(
        "W12_EDA_BASELINE_NN_KEL4/basline_NN.png",
        caption="Kurva Loss Pelatihan Baseline NN (9 Fitur)",
        use_container_width=True
    )

# ==========================================
# 6. FUZZY INFERENCE (W15 - PLACEHOLDER)
# ==========================================
elif menu == "6. Fuzzy Inference":
    st.title("Fuzzy Inference System (FIS)")
    st.warning("🚧 **Tahap Pengembangan (Minggu 15):** Halaman ini akan menampilkan *membership function plots*, *rule base*, output defuzzifikasi, dan penjelasan keputusan tingkat emisi.")

# ==========================================
# 7. PREDICTION / SIMULATION (W16 - PLACEHOLDER)
# ==========================================
elif menu == "7. Prediction / Simulation":
    st.title("Simulasi & Prediksi Emisi Real-Time")
    st.warning("🚧 **Tahap Pengembangan (Minggu 15–16):** Halaman ini akan menyediakan input manual sensor / unggah CSV untuk menjalankan *inference* Neural Network dan menghasilkan keputusan Fuzzy secara *live*.")

# ==========================================
# 8. MODEL COMPARISON (4 MODEL LENGKAP)
# ==========================================
elif menu == "8. Model Comparison":
    st.title("Perbandingan Performa 4 Model")
    st.write(
        "Perbandingan eksperimental seluruh konfigurasi wajib: "
        "**Baseline NN**, **GA + NN**, **PSO + NN**, dan **GA + PSO + NN** pada *Test Set* yang sama."
    )

    df_comp = pd.DataFrame({
        "Model": [
            "Baseline NN (9 Fitur)",
            "GA + NN (7 Fitur)",
            "PSO + NN (9 Fitur)",
            "GA + PSO + NN (7 Fitur)"
        ],
        "Jumlah Fitur": [9, 7, 9, 7],
        "Waktu Latih (detik)": [90.62, 85.55, 26.72, 28.37],
        "Val Loss (MSE)": [0.1697, 0.1740, 0.1989, 0.2085],
        "CO RMSE": [1.1451, 1.1369, 1.0042, 1.0319],
        "CO R²": [0.7588, 0.7623, 0.7885, 0.7766],
        "NOx RMSE": [4.1992, 4.5756, 4.2815, 4.4321],
        "NOx R²": [0.8669, 0.8420, 0.8610, 0.8511]
    })
    st.dataframe(df_comp, use_container_width=True, hide_index=True)

    st.success(
        "**Kesimpulan Sementara:** Model **PSO + NN (9 Fitur)** menghasilkan performa terbaik untuk prediksi CO "
        "(RMSE terendah `1.0042`, R² tertinggi `0.7885`) sekaligus memangkas waktu pelatihan hingga **70% lebih cepat** "
        "dibandingkan Baseline NN. Sementara **GA + PSO + NN (7 Fitur)** menawarkan keseimbangan efisiensi sensor dan kecepatan latih."
    )

    st.divider()
    st.subheader("Visualisasi Perbandingan: Baseline NN vs GA + NN")
    st.image(
        "W13_GA_FEATURE_SELECTION_KEL4/ga_vs_baseline.png",
        caption="Perbandingan Akurasi (R²) & Waktu Pelatihan: Baseline NN vs GA+NN",
        use_container_width=True
    )
