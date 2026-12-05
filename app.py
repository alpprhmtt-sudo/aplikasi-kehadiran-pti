import math
import streamlit as st

# ============================================================
# APLIKASI PTI 38 - KALKULATOR KEHADIRAN MAHASISWA
# Tema: Hitam & Emas | Gaya: Ceria dan penuh ilustrasi
# ============================================================

st.set_page_config(
    page_title="KehadiranKu | Kalkulator Kehadiran",
    page_icon="🎓",
    layout="centered"
)

# -------------------- DESAIN / CSS --------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 10% 5%, rgba(212, 175, 55, .13), transparent 25%),
            radial-gradient(circle at 95% 25%, rgba(255, 214, 102, .08), transparent 22%),
            linear-gradient(145deg, #090909 0%, #171717 55%, #101010 100%);
        color: #F8F3E5;
    }

    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }

    [data-testid="stSidebar"] {
        background: #111111;
    }

    h1, h2, h3, p, label, span, div {
        color: inherit;
    }

    .hero {
        background: linear-gradient(120deg, #242018, #171717 60%, #302713);
        border: 1px solid #9D7B24;
        border-radius: 24px;
        padding: 25px 22px;
        margin: 8px 0 22px 0;
        box-shadow: 0 12px 35px rgba(0,0,0,.35);
        text-align: center;
    }

    .hero-icon {
        font-size: 58px;
        line-height: 1.2;
        margin-bottom: 8px;
    }

    .hero h1 {
        color: #F5D36B;
        font-size: clamp(26px, 5vw, 38px);
        font-weight: 800;
        margin: 5px 0;
    }

    .hero p {
        color: #E7DDBF;
        margin: 8px 0 0 0;
        font-size: 14px;
    }

    .gold-line {
        height: 4px;
        width: 90px;
        margin: 15px auto 0 auto;
        border-radius: 99px;
        background: linear-gradient(90deg, #8C6A18, #FFE28A, #8C6A18);
    }

    .section-title {
        color: #F5D36B;
        font-weight: 700;
        font-size: 21px;
        margin: 8px 0 12px 0;
    }

    .info-card {
        background: linear-gradient(145deg, #242424, #181818);
        border: 1px solid #6F571D;
        border-radius: 17px;
        padding: 15px;
        min-height: 105px;
        box-shadow: 0 7px 18px rgba(0,0,0,.22);
    }

    .info-card .emoji {
        font-size: 25px;
    }

    .info-card .label {
        color: #CFC5A8;
        font-size: 12px;
        margin-top: 5px;
    }

    .info-card .value {
        color: #FFE28A;
        font-size: 23px;
        font-weight: 800;
        margin-top: 2px;
    }

    .result-box {
        border-radius: 18px;
        padding: 18px;
        margin: 12px 0;
        border: 1px solid #B08D32;
        background: linear-gradient(135deg, #2A2415, #171717);
    }

    .result-good {
        border-color: #4FA879;
        background: linear-gradient(135deg, #14291F, #171717);
    }

    .result-bad {
        border-color: #C75A5A;
        background: linear-gradient(135deg, #321919, #171717);
    }

    .result-title {
        font-size: 22px;
        font-weight: 800;
        color: #FFE28A;
    }

    .small-note {
        color: #CFC5A8;
        font-size: 12px;
    }

    div.stButton > button {
        width: 100%;
        border: 1px solid #F0CA58;
        border-radius: 13px;
        background: linear-gradient(100deg, #A77B17, #F0CA58, #B58A25);
        color: #17130A;
        font-weight: 800;
        min-height: 48px;
        transition: .2s ease;
    }

    div.stButton > button:hover {
        border-color: #FFE89B;
        color: #000000;
        transform: translateY(-1px);
        box-shadow: 0 6px 18px rgba(240,202,88,.22);
    }

    div[data-baseweb="input"] input,
    div[data-baseweb="select"] > div {
        background-color: #242424;
        color: #FFF7DF;
        border-color: #806522;
        border-radius: 10px;
    }

    [data-testid="stMetric"] {
        background: #202020;
        border: 1px solid #70571E;
        border-radius: 14px;
        padding: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #D6CBAE !important;
    }

    [data-testid="stMetricValue"] {
        color: #FFE28A !important;
    }

    hr {
        border-color: #55451F;
    }

    .footer {
        text-align: center;
        color: #A99B78;
        font-size: 11px;
        padding: 22px 0 5px 0;
    }
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown("""
<div class="hero">
    <div class="hero-icon">🎓 📚 ✨</div>
    <h1>KehadiranKu</h1>
    <p>Kalkulator Persentase Kehadiran Mahasiswa & Syarat Mengikuti UAS</p>
    <div class="gold-line"></div>
    <p>Rajin hadir, kuliah makin lancar! 🚀</p>
</div>
""", unsafe_allow_html=True)

# -------------------- KARTU FITUR --------------------
st.markdown('<div class="section-title">🌟 Apa yang bisa kamu hitung?</div>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    <div class="info-card">
      <div class="emoji">🗓️</div>
      <div class="label">Total pertemuan</div>
      <div class="value">Kuliah</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="info-card">
      <div class="emoji">🙋</div>
      <div class="label">Jumlah kehadiran</div>
      <div class="value">Hadir</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="info-card">
      <div class="emoji">🏆</div>
      <div class="label">Pengecekan</div>
      <div class="value">Syarat UAS</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown('<div class="section-title">📝 Masukkan Data Kehadiran</div>', unsafe_allow_html=True)
st.caption("Isi data sesuai jumlah pertemuan kuliah yang sudah berlangsung.")

# -------------------- INPUT --------------------
with st.container(border=True):
    total = st.number_input(
        "🗓️ Total pertemuan kuliah",
        min_value=1,
        max_value=1000,
        step=1,
        value=16
    )

    hadir = st.number_input(
        "🙋 Jumlah kehadiran mahasiswa",
        min_value=0,
        max_value=int(total),
        step=1,
        value=min(14, int(total))
    )

    syarat = st.number_input(
        "🎯 Minimal persentase kehadiran untuk ikut UAS (%)",
        min_value=1,
        max_value=100,
        step=1,
        value=75
    )

    hitung = st.button("✨ HITUNG KEHADIRAN", use_container_width=True)

# -------------------- HASIL --------------------
if hitung:
    tidak_hadir = int(total) - int(hadir)
    persentase = (hadir / total) * 100
    memenuhi = persentase >= syarat

    # Pembulatan ke atas jumlah minimal pertemuan yang harus dihadiri.
    minimal_hadir = math.ceil(total * syarat / 100)
    maksimal_absen = int(total) - minimal_hadir

    st.divider()
    st.markdown('<div class="section-title">📊 Hasil Perhitungan</div>', unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    with m1:
        st.metric("Persentase Kehadiran", f"{persentase:.2f}%")
    with m2:
        st.metric("Jumlah Tidak Hadir", f"{tidak_hadir} kali")

    st.progress(min(persentase / 100, 1.0), text=f"Tingkat kehadiran: {persentase:.2f}%")

    if memenuhi:
        st.markdown(f"""
        <div class="result-box result-good">
          <div class="result-title">🎉 SELAMAT! Memenuhi Syarat UAS</div>
          <p>Kehadiran kamu sudah mencapai <b>{persentase:.2f}%</b>,
          yaitu sama dengan atau lebih dari batas minimal <b>{syarat}%</b>.</p>
          <p>Terus pertahankan semangat kuliahnya! 🌟</p>
        </div>
        """, unsafe_allow_html=True)
        st.balloons()
    else:
        kekurangan = minimal_hadir - int(hadir)
        st.markdown(f"""
        <div class="result-box result-bad">
          <div class="result-title">⚠️ Belum Memenuhi Syarat UAS</div>
          <p>Kehadiran kamu baru <b>{persentase:.2f}%</b>,
          sedangkan batas minimal adalah <b>{syarat}%</b>.</p>
          <p>Jumlah kehadiran masih kurang sekitar <b>{kekurangan}</b>
          pertemuan dari total yang dimasukkan.</p>
        </div>
        """, unsafe_allow_html=True)

    # Grafik sederhana jumlah hadir dan tidak hadir
    st.markdown("#### 📈 Grafik Kehadiran")
    st.bar_chart(
        {"Jumlah Pertemuan": {"Hadir": int(hadir), "Tidak Hadir": tidak_hadir}},
        color="#E5BD4F"
    )

    st.markdown("#### 💡 Ringkasan")
    r1, r2 = st.columns(2)
    with r1:
        st.metric("Minimal harus hadir", f"{minimal_hadir} pertemuan")
    with r2:
        st.metric("Maksimal boleh absen", f"{maksimal_absen} pertemuan")

    st.info(
        f"Catatan: Dengan total {int(total)} pertemuan dan syarat {int(syarat)}%, "
        f"mahasiswa minimal harus hadir {minimal_hadir} kali. "
        f"Jadi maksimal tidak hadir adalah {maksimal_absen} kali."
    )

else:
    st.markdown("""
    <div class="result-box">
      <div class="result-title">🎯 Siap menghitung?</div>
      <p>Masukkan data kehadiran, lalu tekan tombol <b>HITUNG KEHADIRAN</b>
      untuk melihat persentase dan status syarat UAS kamu.</p>
      <p>✨ Semangat kuliah dan jangan lupa presensi!</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------- INFORMASI --------------------
with st.expander("📖 Cara Menggunakan Aplikasi"):
    st.markdown("""
    1. Masukkan total pertemuan kuliah.
    2. Masukkan jumlah pertemuan saat kamu hadir.
    3. Masukkan batas minimal kehadiran yang ditentukan kampus atau dosen.
    4. Tekan tombol **HITUNG KEHADIRAN**.
    5. Lihat persentase, grafik, dan status kelayakan mengikuti UAS.

    **Rumus yang digunakan:**

    Persentase Kehadiran = (Jumlah Hadir / Total Pertemuan) × 100%

    Maksimal Tidak Hadir = Total Pertemuan − Minimal Jumlah Hadir
    """)

st.markdown("""
<div class="footer">
  Dibuat untuk Tugas Pengantar Teknologi Informasi (PTI) • Aplikasi Nomor 38<br>
  🎓 Belajar, hadir, dan raih prestasi! ✨
</div>
""", unsafe_allow_html=True)
    
