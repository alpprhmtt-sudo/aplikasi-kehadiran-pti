import math
import pandas as pd
import streamlit as st

# ==========================================================
# PTI NOMOR 38 - KALKULATOR KEHADIRAN MAHASISWA
# Tema: Ungu-Putih | Gaya: Modern dan Profesional
# ==========================================================

st.set_page_config(
    page_title="Attendly | Kalkulator Kehadiran",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ----------------------------- STYLE -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
    background:
      radial-gradient(circle at 92% 3%, rgba(139,92,246,.13), transparent 25%),
      linear-gradient(180deg, #F8F6FF 0%, #FFFFFF 58%, #F7F5FF 100%);
    color: #292044;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 900px; padding-top: 1.5rem; padding-bottom: 2rem; }

.hero {
    background: linear-gradient(125deg, #30205F 0%, #6541A5 58%, #9875E8 100%);
    border-radius: 25px; padding: 27px 23px; color: white;
    box-shadow: 0 14px 35px rgba(82,52,145,.20);
    margin-bottom: 23px; position: relative; overflow: hidden;
}
.hero:after {
    content: "✦"; position: absolute; right: 22px; top: -10px;
    font-size: 115px; color: rgba(255,255,255,.13);
}
.hero-top { display: flex; align-items: center; gap: 17px; position: relative; z-index: 1; }
.hero-art {
    display: flex; align-items: center; justify-content: center;
    min-width: 82px; height: 82px; border-radius: 23px;
    background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.25);
    font-size: 43px;
}
.hero h1 { color: #FFFFFF; font-size: clamp(28px,5vw,39px); font-weight: 800; margin: 0; letter-spacing: -.8px; }
.hero p { color: #F0EAFE; margin: 7px 0 0; font-size: 13px; line-height: 1.6; max-width: 570px; }
.hero-tag {
    display: inline-block; margin-top: 18px; background: rgba(255,255,255,.15);
    color: #FFFFFF; border: 1px solid rgba(255,255,255,.24);
    border-radius: 30px; padding: 6px 12px; font-size: 11px; font-weight: 600;
}
.section-heading { color: #382568; font-size: 20px; font-weight: 800; margin: 19px 0 5px; }
.section-sub { color: #766D8D; font-size: 12px; margin-bottom: 13px; }
.feature-card {
    background: #FFFFFF; border: 1px solid #E6DDF8; border-radius: 17px;
    padding: 15px 13px; min-height: 126px;
    box-shadow: 0 5px 17px rgba(82,52,145,.055);
}
.feature-icon {
    width: 40px; height: 40px; display: flex; align-items: center;
    justify-content: center; background: #F0EAFE; border-radius: 12px;
    font-size: 21px; margin-bottom: 10px;
}
.feature-title { color: #3E2B70; font-size: 13px; font-weight: 700; }
.feature-desc { color: #817895; font-size: 10px; margin-top: 4px; line-height: 1.45; }
.result-panel {
    background: linear-gradient(135deg,#FFFFFF,#F5F0FF);
    border: 1px solid #E1D5F8; border-radius: 19px; padding: 18px; margin: 12px 0;
}
.status-good {
    background: #ECF9F1; border: 1px solid #BCE7CC;
    border-radius: 15px; padding: 15px; color: #17643A;
}
.status-bad {
    background: #FFF2F1; border: 1px solid #F1C9C5;
    border-radius: 15px; padding: 15px; color: #96352E;
}
.status-title { font-size: 17px; font-weight: 800; margin-bottom: 5px; }
div.stButton > button {
    width: 100%; border: 0; border-radius: 12px; min-height: 48px;
    color: white; font-weight: 700;
    background: linear-gradient(100deg,#6541A5,#8B5CF6);
    box-shadow: 0 7px 16px rgba(101,65,165,.20);
}
div.stButton > button:hover {
    color: white; border: 0;
    background: linear-gradient(100deg,#52338C,#7848DB);
}
[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E6DDF8;
    border-radius: 15px; padding: 13px;
    box-shadow: 0 4px 13px rgba(82,52,145,.045);
}
[data-testid="stMetricLabel"] { color: #766D8D !important; }
[data-testid="stMetricValue"] { color: #6843AE !important; font-weight: 800; }
.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#6541A5,#B49AF2);
}
div[data-testid="stExpander"] {
    background: #FFFFFF; border: 1px solid #E6DDF8; border-radius: 13px;
}
hr { border-color: #EAE4F5; }
.footer { text-align: center; color: #9188A3; font-size: 11px; padding: 22px 0 5px; }

@media (max-width: 600px) {
    .hero { padding: 22px 17px; }
    .hero-art { min-width: 66px; height: 66px; font-size: 34px; }
    .feature-card { min-height: 119px; }
}
</style>
""", unsafe_allow_html=True)

# ------------------------------ HEADER ------------------------------
st.markdown("""
<div class="hero">
  <div class="hero-top">
    <div class="hero-art">🎓</div>
    <div>
      <h1>Attendly</h1>
      <p>Kalkulator persentase kehadiran mahasiswa dan pemeriksa syarat mengikuti UAS.</p>
    </div>
  </div>
  <div class="hero-tag">💜 SMART ATTENDANCE CHECKER &nbsp; • &nbsp; PTI PROJECT 38</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------- FEATURE CARDS ----------------------------
st.markdown(
    '<div class="section-heading">Ringkasan Fitur</div>'
    '<div class="section-sub">Kelola dan periksa kehadiran kuliah dengan cepat dan mudah.</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)
features = [
    (col1, "🗓️", "Data Pertemuan", "Masukkan total jadwal kuliah."),
    (col2, "🙋", "Catatan Hadir", "Hitung jumlah hadir dan absen."),
    (col3, "🏆", "Cek Syarat UAS", "Periksa batas minimal kehadiran.")
]
for col, icon, title, desc in features:
    with col:
        st.markdown(
            f'<div class="feature-card"><div class="feature-icon">{icon}</div>'
            f'<div class="feature-title">{title}</div><div class="feature-desc">{desc}</div></div>',
            unsafe_allow_html=True
        )

# -------------------------------- INPUT --------------------------------
st.markdown(
    '<div class="section-heading">📝 Masukkan Data Kehadiran</div>'
    '<div class="section-sub">Isi data sesuai catatan perkuliahan kamu.</div>',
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
    hitung = st.button("✨ Hitung Persentase Kehadiran", use_container_width=True)

# ------------------------------- RESULTS -------------------------------
if hitung:
    total_int = int(total)
    hadir_int = int(hadir)
    syarat_int = int(syarat)

    tidak_hadir = total_int - hadir_int
    persentase = (hadir_int / total_int) * 100

    # Pembulatan ke atas memastikan jumlah minimal kehadiran mencapai syarat.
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
            f'<b>{syarat_int}%</b>. Kamu masih perlu hadir <b>{kurang} kali</b> dari '
            f'pertemuan yang dihitung untuk mencapai batas minimal.</div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-heading">📈 Grafik Kehadiran</div>', unsafe_allow_html=True)
    chart_data = pd.DataFrame(
        {"Jumlah Pertemuan": [hadir_int, tidak_hadir]},
        index=["Hadir", "Tidak hadir"]
    )
    st.bar_chart(chart_data, color="#8055C8", height=230)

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
      <div style="font-size:17px;font-weight:800;color:#56368F;margin:6px 0;">Siap cek kehadiranmu?</div>
      <div style="font-size:12px;color:#766D8D;line-height:1.65;">
        Masukkan data perkuliahan, lalu tekan tombol hitung untuk melihat persentase,
        grafik kehadiran, dan status kelayakan mengikuti UAS.
      </div>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------- USER GUIDE -----------------------------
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
