import math
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Attendly | Kehadiran Mahasiswa", page_icon="🎓", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'Inter',sans-serif;}
.stApp {background:radial-gradient(circle at 90% 2%,rgba(76,145,240,.12),transparent 24%),linear-gradient(180deg,#F5F9FF 0%,#FFFFFF 55%,#F4F8FE 100%);color:#172B4D;}
[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:900px;padding-top:1.5rem;padding-bottom:2rem;}
.hero{background:linear-gradient(125deg,#12345B 0%,#1F5CA8 58%,#4389E8 100%);border-radius:25px;padding:28px 24px;color:white;box-shadow:0 14px 35px rgba(24,75,135,.18);margin-bottom:22px;position:relative;overflow:hidden;}
.hero:after{content:"✦";position:absolute;right:24px;top:0;font-size:105px;color:rgba(255,255,255,.12);}
.hero-top{display:flex;align-items:center;gap:17px;position:relative;z-index:1;}
.hero-art{display:flex;align-items:center;justify-content:center;min-width:82px;height:82px;border-radius:23px;background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.25);font-size:43px;}
.hero h1{color:white;font-size:clamp(27px,5vw,38px);font-weight:800;margin:0;letter-spacing:-.8px;}
.hero p{color:#EAF3FF;margin:7px 0 0;font-size:13px;line-height:1.6;max-width:560px;}
.hero-tag{display:inline-block;margin-top:18px;background:rgba(255,255,255,.15);color:white;border:1px solid rgba(255,255,255,.24);border-radius:30px;padding:6px 12px;font-size:11px;font-weight:600;}
.section-heading{color:#12345B;font-size:20px;font-weight:800;margin:18px 0 5px;}
.section-sub{color:#63758B;font-size:12px;margin-bottom:13px;}
.feature-card{background:white;border:1px solid #DCE9F8;border-radius:17px;padding:15px 13px;min-height:125px;box-shadow:0 5px 17px rgba(30,76,130,.055);}
.feature-icon{width:39px;height:39px;display:flex;align-items:center;justify-content:center;background:#EAF3FF;border-radius:12px;font-size:21px;margin-bottom:10px;}
.feature-title{color:#183B65;font-size:13px;font-weight:700;}
.feature-desc{color:#718198;font-size:10px;margin-top:4px;line-height:1.4;}
.result-panel{background:linear-gradient(135deg,#FFFFFF,#F2F7FF);border:1px solid #CFE1F7;border-radius:19px;padding:18px;margin:12px 0;}
.status-good{background:#EAF8F0;border:1px solid #B8E5CA;border-radius:15px;padding:15px;color:#17643A;}
.status-bad{background:#FFF2F0;border:1px solid #F2C7C2;border-radius:15px;padding:15px;color:#9A3028;}
.status-title{font-size:17px;font-weight:800;margin-bottom:5px;}
div.stButton>button{width:100%;border:0;border-radius:12px;min-height:47px;color:white;font-weight:700;background:linear-gradient(100deg,#1D5FB8,#347FDF);box-shadow:0 7px 16px rgba(36,107,206,.18);}
div.stButton>button:hover{color:white;border:0;background:linear-gradient(100deg,#164D99,#286FCB);}
[data-testid="stMetric"]{background:white;border:1px solid #DCE8F6;border-radius:15px;padding:13px;box-shadow:0 4px 13px rgba(30,76,130,.045);}
[data-testid="stMetricLabel"]{color:#63758B!important;}
[data-testid="stMetricValue"]{color:#1D5FB8!important;font-weight:800;}
.stProgress>div>div>div>div{background:linear-gradient(90deg,#246BCE,#69A8F5);}
div[data-testid="stExpander"]{background:white;border:1px solid #DCE8F6;border-radius:13px;}
hr{border-color:#E1EAF5;}
.footer{text-align:center;color:#8291A5;font-size:11px;padding:22px 0 5px;}
@media(max-width:600px){.hero{padding:22px 17px}.hero-art{min-width:66px;height:66px;font-size:34px}.feature-card{min-height:118px}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div class="hero-top">
  <div class="hero-art">🎓</div>
  <div><h1>Attendly</h1><p>Kalkulator Persentase Kehadiran Mahasiswa dan Pemeriksa Syarat Mengikuti UAS.</p></div>
 </div>
 <div class="hero-tag">📘 SMART ATTENDANCE CHECKER &nbsp; • &nbsp; PTI PROJECT 38</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-heading">Ringkasan Fitur</div><div class="section-sub">Pantau kehadiran kuliah dengan cara yang cepat dan mudah.</div>', unsafe_allow_html=True)
c1,c2,c3=st.columns(3)
for col,icon,title,desc in [
 (c1,"🗓️","Data Pertemuan","Masukkan total jadwal kuliah."),
 (c2,"🙋","Catatan Hadir","Hitung jumlah hadir dan absen."),
 (c3,"🏅","Cek Syarat UAS","Periksa batas minimal kehadiran.")
]:
 with col:
  st.markdown(f'<div class="feature-card"><div class="feature-icon">{icon}</div><div class="feature-title">{title}</div><div class="feature-desc">{desc}</div></div>',unsafe_allow_html=True)

st.markdown('<div class="section-heading">📝 Masukkan Data Kehadiran</div><div class="section-sub">Isi angka sesuai catatan perkuliahan kamu.</div>',unsafe_allow_html=True)
with st.container(border=True):
 total=st.number_input("Total pertemuan kuliah",min_value=1,max_value=1000,value=16,step=1)
 hadir=st.number_input("Jumlah pertemuan hadir",min_value=0,max_value=int(total),value=min(14,int(total)),step=1)
 syarat=st.number_input("Minimal persentase kehadiran untuk ikut UAS (%)",min_value=1,max_value=100,value=75,step=1)
 hitung=st.button("Hitung Persentase Kehadiran",use_container_width=True)

if hitung:
 total_i,hadir_i,syarat_i=int(total),int(hadir),int(syarat)
 tidak_hadir=total_i-hadir_i
 persentase=(hadir_i/total_i)*100
 minimal_hadir=math.ceil(total_i*syarat_i/100)
 maksimal_absen=total_i-minimal_hadir
 st.markdown('<div class="section-heading">📊 Hasil Perhitungan</div>',unsafe_allow_html=True)
 k1,k2,k3=st.columns(3)
 k1.metric("Persentase Hadir",f"{persentase:.2f}%")
 k2.metric("Total Hadir",f"{hadir_i} kali")
 k3.metric("Tidak Hadir",f"{tidak_hadir} kali")
 st.progress(min(persentase/100,1.0),text=f"Persentase kehadiran: {persentase:.2f}%")
 if persentase>=syarat_i:
  st.markdown(f'<div class="status-good"><div class="status-title">✅ Memenuhi Syarat Mengikuti UAS</div>Kehadiran kamu sebesar <b>{persentase:.2f}%</b> sudah mencapai batas minimal <b>{syarat_i}%</b>. Pertahankan kehadiranmu!</div>',unsafe_allow_html=True)
  st.balloons()
 else:
  kurang=minimal_hadir-hadir_i
  st.markdown(f'<div class="status-bad"><div class="status-title">⚠️ Belum Memenuhi Syarat UAS</div>Kehadiran kamu sebesar <b>{persentase:.2f}%</b>, masih di bawah batas minimal <b>{syarat_i}%</b>. Berdasarkan total pertemuan ini, masih kurang <b>{kurang} kali hadir</b> untuk mencapai batas tersebut.</div>',unsafe_allow_html=True)
 st.markdown('<div class="section-heading">Grafik Kehadiran</div>',unsafe_allow_html=True)
 chart=pd.DataFrame({"Jumlah Pertemuan":[hadir_i,tidak_hadir]},index=["Hadir","Tidak hadir"])
 st.bar_chart(chart,color="#347FDF",height=230)
 st.markdown('<div class="section-heading">💡 Ringkasan Batas Kehadiran</div>',unsafe_allow_html=True)
 a,b=st.columns(2)
 a.metric("Minimal harus hadir",f"{minimal_hadir} kali")
 b.metric("Maksimal boleh absen",f"{maksimal_absen} kali")
 st.info(f"Rumus: ({hadir_i} ÷ {total_i}) × 100 = {persentase:.2f}%. Dengan syarat minimal {syarat_i}%, kamu perlu hadir setidaknya {minimal_hadir} dari {total_i} pertemuan.")
else:
 st.markdown('<div class="result-panel"><div style="font-size:28px;">📈 ✨</div><div style="font-size:17px;font-weight:800;color:#174A86;margin:5px 0;">Siap cek kehadiranmu?</div><div style="font-size:12px;color:#63758B;line-height:1.6;">Masukkan data di atas, lalu tekan tombol hitung untuk melihat persentase, grafik kehadiran, dan status kelayakan mengikuti UAS.</div></div>',unsafe_allow_html=True)

with st.expander("📖 Cara Menggunakan Aplikasi"):
 st.markdown("""
 1. Masukkan total pertemuan kuliah.
 2. Masukkan jumlah pertemuan saat kamu hadir.
 3. Masukkan minimal persentase kehadiran sesuai aturan kampus atau dosen.
 4. Tekan tombol **Hitung Persentase Kehadiran**.
 5. Lihat hasil persentase, grafik, dan status syarat mengikuti UAS.

 **Rumus:**
 - Persentase Kehadiran = (Jumlah Hadir ÷ Total Pertemuan) × 100%
 - Minimal Jumlah Hadir = pembulatan ke atas dari (Total Pertemuan × Syarat ÷ 100)
 - Maksimal Tidak Hadir = Total Pertemuan − Minimal Jumlah Hadir
 """)
st.markdown('<div class="footer">Attendly • Aplikasi PTI Nomor 38<br>Dibuat untuk membantu menghitung persentase kehadiran mahasiswa. 🎓</div>',unsafe_allow_html=True)
    dir, dan raih prestasi! ✨
</div>
""", unsafe_allow_html=True)
    
