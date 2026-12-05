import math
import pandas as pd
import streamlit as st

# ==========================================================
# PTI NOMOR 38 - KALKULATOR KEHADIRAN MAHASISWA
# Tema: Hitam-Emas | Modern dan Profesional
# ==========================================================

st.set_page_config(
    page_title="Attendly | Kalkulator Kehadiran",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
    background:
      radial-gradient(circle at 92% 2%, rgba(212,175,55,.12), transparent 25%),
      linear-gradient(180deg, #101114 0%, #17181C 55%, #101114 100%);
    color: #F5F1E6;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 900px; padding-top: 1.5rem; padding-bottom: 2rem; }

.hero {
    background: linear-gradient(125deg, #171717 0%, #29251A 58%, #51401A 100%);
    border: 1px solid rgba(220,184,76,.48);
    border-radius: 25px; padding: 28px 23px; color: #FFF;
    box-shadow: 0 14px 38px rgba(0,0,0,.28);
    margin-bottom: 23px; position: relative; overflow: hidden;
}
.hero:after {
    content: "✦"; position: absolute; right: 22px; top: -12px;
    font-size: 120px; color: rgba(226,190,83,.13);
}
.hero-top { display: flex; align-items: center; gap: 17px; position: relative; z-index: 1; }
.hero-art {
    display: flex; align-items: center; justify-content: center;
    min-width: 82px; height: 82px; border-radius: 23px;
    background: rgba(225,190,85,.12);
    border: 1px solid rgba(225,190,85,.35); font-size: 43px;
}
.hero h1 { color: #F2D477; font-size: clamp(28px,5vw,39px); font-weight: 800; margin: 0; letter-spacing: -.8px; }
.hero p { color: #D8D0BC; margin: 7px 0 0; font-size: 13px; line-height: 1.6; max-width: 570px; }
.hero-tag {
    display: inline-block; margin-top: 18px; background: rgba(225,190,85,.12);
    color: #F2D477; border: 1px solid rgba(225,190,85,.3);
    border-radius: 30px; padding: 6px 12px; font-size: 11px; font-weight: 700;
}
.section-heading { color: #F2D477; font-size: 20px; font-weight: 800; margin: 19px 0 5px; }
.section-sub { color: #B7B1A3; font-size: 12px; margin-bottom: 13px; }
.feature-card {
    background: linear-gradient(145deg,#202125,#191A1D);
    border: 1px solid rgba(218,181,72,.34); border-radius: 17px;
    padding: 15px 13px; min-height: 126px;
    box-shadow: 0 5px 17px rgba(0,0,0,.16);
}
.feature-icon {
    width: 40px; height: 40px; display: flex; align-items: center;
    justify-content: center; background: rgba(224,187,77,.13);
    border: 1px solid rgba(224,187,77,.22); border-radius: 12px;
    font-size: 21px; margin-bottom: 10px;
}
.feature-title { color: #F2D477; font-size: 13px; font-weight: 700; }
.feature-desc { color: #B7B1A3; font-size: 10px; margin-top: 4px; line-height: 1.45; }
.result-panel {
    background: linear-gradient(135deg,#242326,#1A1A1B);
    border: 1px solid rgba(218,181,72,.36);
    border-radius: 19px; padding: 18px; margin: 12px 0;
}
.status-good {
    background: #173324; border: 1px solid #3E8058;
    border-radius: 15px; padding: 15px; color: #C8F0D5;
}
.status-bad {
    background: #3A2422; border: 1px solid #96534C;
    border-radius: 15px; padding: 15px; color: #FFD8D2;
}
.status-title { font-size: 17px; font-weight: 800; margin-bottom: 5px; }
div.stButton > button {
    width: 100%; border: 0; border-radius: 12px; min-height: 48px;
    color: #171717; font-weight: 800;
    background: linear-gradient(100deg,#C49A32,#F2D477);
    box-shadow: 0 7px 18px rgba(205,166,56,.17);
}
div.stButton > button:hover {
    color: #111; border: 0;
    background: linear-gradient(100deg,#D5AD49,#FFE69A);
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg,#242529,#1B1C1F);
    border: 1px solid rgba(218,181,72,.30);
    border-radius: 15px; padding: 13px;
    box-shadow: 0 4px 13px rgba(0,0,0,.15);
}
[data-testid="stMetricLabel"] { color: #C5BFAF !important; }
[data-testid="stMetricValue"] { color: #F2D477 !important; font-weight: 800; }
.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#B78A27,#F4D779);
}
div[data-testid="stExpander"] {
    background: #202125; border: 1px solid rgba(218,181,72,.3); border-radius: 13px;
}
div[data-testid="stExpander"] summary { color: #F2D477; }
.stMarkdown, label, .stNumberInput label { color: #E9E3D5; }
input {
    background-color: #F8F7F2 !important;
    color: #1D1D1D !important;
    border-radius: 10px !important;
}
[data-testid="stAlert"] { border-radius: 13px; }
hr { border-color: rgba(218,181,72,.2); }
.footer { text-align: center; color: #8F897C; font-size: 11px; padding: 22px 0 5px; }
@media (max-width: 600px) {
    .hero { padding: 22px 17px; }
    .hero-art { min-width: 66px; height: 66px; font-size: 34px; }
    .feature-card { min-height: 119px; }
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="hero">
  <div class="hero-top">
    <div class="hero-art">🎓</div>
    <div>
      <h1>Attendly</h1>
      <p>Kalkulator persentase kehadiran mahasiswa dan pemeriksa syarat mengikuti UAS.</p>
    </div>
  </div>
  <div class="hero-tag">✦ SMART ATTENDANCE CHECKER &nbsp; • &nbsp; PTI PROJECT 38</div>
</div>
""", unsafe_allow_html=True)

# KARTU FITUR
st.markdown(
    '<div class="section-heading">✦ Ringkasan Fitur</div>'
    '<div class="section-sub">Pantau kehadiran kuliah dengan tampilan yang sederhana dan elegan.</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)
features = [
    (c1, "🗓️", "Data Pertemuan", "Masukkan total jadwal kuliah."),
    (c2, "🙋", "Catatan Hadir", "Hitung jumlah hadir dan absen."),
    (c3, "🏆", "Cek Syarat UAS", "Periksa batas minimal kehadiran.")
]
for col, icon, title, desc in features:
    with col:
        st.markdown(
            f'<div class="feature-card"><div class="feature-icon">{icon}</div>'
            f'<div class="feature-title">{title}</div><div class="feature-desc">{desc}</div></div>',
            unsafe_allow_html=True
        )

# INPUT
st.markdown(
    '<div class="section-heading">📝 Masukkan Data Kehadiran</div>'
    '<div class="section-sub">Isi data sesuai jumlah pertemuan dan catatan kuliah kamu.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):
    total = st.number_input(
        "Total pertemuan kuliah", min_value=1, max_value=1000,
        value=16, step=1, help="Jumlah seluruh pertemuan yang dihitung."
    )
    hadir = st.number_input(
        "Jumlah pertemuan hadir", min_value=0, max_value=int(total),
        value=min(14, int(total)), step=1,
        help="Jumlah pertemuan yang benar-benar kamu hadiri."
    )
    syarat = st.number_input(
        "Minimal persentase kehadiran untuk ikut UAS (%)",
        min_value=1, max_value=100, value=75, step=1,
        help="Sesuaikan dengan ketentuan dosen atau kampus."
    )
    hitung = st.button("✦ Hitung Persentase Kehadiran", use_container_width=True)

# HASIL
if hitung:
    total_int = int(total)
    hadir_int = int(hadir)
    syarat_int = int(syarat)

    tidak_hadir = total_int - hadir_int
    persentase = (hadir_int / total_int) * 100

    # Pembulatan ke atas agar jumlah minimal hadir benar-benar memenuhi syarat.
    minimal_hadir = math.ceil(total_int * syarat_int / 100)
    maksimal_absen = total_int - minimal_hadir
    memenuhi = persentase >= syarat_int

    st.markdown('<div class="section-heading">📊 Hasil Perhitungan</div>', unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    m1.metric("Persentase Hadir", f"{persentase:.2f}%")
    m2.metric("Total Hadir", f"{hadir_int} kali")
    m3.metric("Tidak Hadir", f"{tidak_hadir} kali")

    st.progress(min(persentase / 100, 1.0), text=f"Persentase kehadiran: {persentase:.2f}%")

    if memenuhi:
        st.markdown(
            f'<div class="status-good"><div class="status-title">✅ Memenuhi Syarat Mengikuti UAS</div>'
            f'Kehadiran kamu sebesar <b>{persentase:.2f}%</b> sudah mencapai batas minimal '
            f'<b>{syarat_int}%</b>. Pertahankan kehadiranmu!</div>',
            unsafe_allow_html=True
        )
        st.balloons()
    else:
        kurang = minimal_hadir - hadir_int
        st.markdown(
            f'<div class="status-bad"><div class="status-title">⚠️ Belum Memenuhi Syarat UAS</div>'
            f'Kehadiran kamu sebesar <b>{persentase:.2f}%</b>, masih di bawah batas minimal '
            f'<b>{syarat_int}%</b>. Berdasarkan total pertemuan ini, kamu perlu hadir '
            f'<b>{kurang} kali lagi</b> untuk mencapai batas minimal.</div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-heading">📈 Grafik Kehadiran</div>', unsafe_allow_html=True)
    chart_data = pd.DataFrame(
        {"Jumlah Pertemuan": [hadir_int, tidak_hadir]},
        index=["Hadir", "Tidak hadir"]
    )
    st.bar_chart(chart_data, color="#D7B653", height=230)

    st.markdown('<div class="section-heading">💡 Ringkasan Batas Kehadiran</div>', unsafe_allow_html=True)
    r1, r2 = st.columns(2)
    r1.metric("Minimal harus hadir", f"{minimal_hadir} kali")
    r2.metric("Maksimal boleh absen", f"{maksimal_absen} kali")

    st.info(
        f"Rumus: ({hadir_int} ÷ {total_int}) × 100 = {persentase:.2f}%. "
        f"Dengan syarat minimal {syarat_int}%, kamu perlu hadir setidaknya "
        f"{minimal_hadir} dari {total_int} pertemuan."
    )
else:
    st.markdown("""
    <div class="result-panel">
      <div style="font-size:29px;">📊 ✨</div>
      <div style="font-size:17px;font-weight:800;color:#F2D477;margin:6px 0;">Siap cek kehadiranmu?</div>
      <div style="font-size:12px;color:#C5BFAF;line-height:1.65;">
        Masukkan data perkuliahan, lalu tekan tombol hitung untuk melihat persentase,
        grafik kehadiran, dan status kelayakan mengikuti UAS.
      </div>
    </div>
    """, unsafe_allow_html=True)

# PANDUAN
with st.expander("📖 Cara Menggunakan Aplikasi"):
    st.markdown("""
    1. Masukkan total pertemuan kuliah.
    2. Masukkan jumlah pertemuan saat kamu hadir.
    3. Masukkan minimal persentase kehadiran sesuai aturan kampus atau dosen.
    4. Tekan tombol **Hitung Persentase Kehadiran**.
    5. Lihat hasil persentase, grafik, dan status syarat mengikuti UAS.

    **Rumus perhitungan:**
    - Persentase Kehadiran = (Jumlah Hadir ÷ Total Pertemuan) × 100%
    - Minimal Jumlah Hadir = pembulatan ke atas dari (Total Pertemuan × Syarat ÷ 100)
    - Maksimal Tidak Hadir = Total Pertemuan − Minimal Jumlah Hadir
    """)

st.markdown("""
<div class="footer">
  Attendly • Aplikasi PTI Nomor 38<br>
  Dibuat untuk membantu menghitung persentase kehadiran mahasiswa. 🎓
</div>
""", unsafe_allow_html=True)
