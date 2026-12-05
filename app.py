from datetime import date, datetime, timedelta, timezone

import streamlit as st

# =====================================================================
# Aplikasi Penghitung Persentase Kehadiran Kuliah dan Syarat Ikut UAS
# (Countdown) - dibuat dengan Python + Streamlit
# =====================================================================

st.set_page_config(
    page_title="Kehadiran Kuliah & Syarat UAS",
    page_icon="🎓",
    layout="centered",
)

# Sedikit gaya agar tampilan lebih rapi di HP maupun desktop
st.markdown(
    """
    <style>
    .block-container {padding-top: 2rem; padding-bottom: 3rem;}
    h1 {font-size: 1.7rem !important; line-height: 1.3 !important;}
    div[data-testid="stMetric"] {
        background: rgba(128, 128, 128, 0.08);
        border-radius: 12px;
        padding: 12px 14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]


def tanggal_lengkap(d: date) -> str:
    """Contoh: Senin, 12 Januari 2027"""
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def tanggal_singkat(d: date) -> str:
    """Contoh: 12 Jan 2027"""
    return f"{d.day} {BULAN[d.month - 1][:3]} {d.year}"


def hari_ini_wib() -> date:
    """Tanggal hari ini menurut WIB (UTC+7), supaya countdown akurat
    walaupun server Streamlit Cloud memakai zona waktu UTC."""
    return datetime.now(timezone(timedelta(hours=7))).date()


# =====================================================================
# Judul
# =====================================================================
st.title(
    "🎓 Aplikasi Penghitung Persentase Kehadiran Kuliah "
    "dan Syarat Ikut UAS (Countdown)"
)
st.caption(
    "Isi data mata kuliahmu, lalu lihat persentase kehadiran, "
    "status syarat UAS, dan hitung mundur menuju UAS."
)

# =====================================================================
# 1. Input data
# =====================================================================
st.subheader("📝 Data Mata Kuliah")

with st.container(border=True):
    nama_mk = st.text_input("Nama mata kuliah", value="Pengantar Teknologi Informasi")
    nama_mk = nama_mk.strip() or "Mata kuliah ini"

    kol1, kol2 = st.columns(2)
    total = kol1.number_input(
        "Total pertemuan dalam satu semester",
        min_value=1,
        max_value=40,
        value=16,
        step=1,
        help="Biasanya 14 atau 16 pertemuan.",
    )
    total = int(total)

    berlangsung = kol2.number_input(
        "Pertemuan yang sudah berlangsung",
        min_value=1,
        max_value=total,
        value=min(10, total),
        step=1,
        help="Jumlah pertemuan yang sudah terlaksana sampai hari ini.",
    )
    berlangsung = int(berlangsung)

    kol3, kol4 = st.columns(2)
    hadir = kol3.number_input(
        "Jumlah pertemuan yang sudah dihadiri",
        min_value=0,
        max_value=berlangsung,
        value=min(8, berlangsung),
        step=1,
    )
    hadir = int(hadir)

    tgl_uas = kol4.date_input(
        "Tanggal pelaksanaan UAS",
        value=hari_ini_wib() + timedelta(days=30),
        format="DD/MM/YYYY",
    )

    syarat = st.slider(
        "Batas minimal kehadiran untuk ikut UAS (%)",
        min_value=0,
        max_value=100,
        value=75,
        step=1,
    )
    syarat = int(syarat)

# =====================================================================
# 2. Countdown menuju UAS
# =====================================================================
st.subheader("⏳ Countdown Menuju UAS")

hari_ini = hari_ini_wib()
selisih = (tgl_uas - hari_ini).days

with st.container(border=True):
    cd1, cd2 = st.columns(2)
    if selisih > 0:
        cd1.metric("Sisa waktu", f"{selisih} hari")
    elif selisih == 0:
        cd1.metric("Sisa waktu", "Hari H!")
    else:
        cd1.metric("Sisa waktu", "Sudah lewat")
    cd2.metric("Tanggal UAS", tanggal_singkat(tgl_uas))

    if selisih > 7:
        minggu, hari_sisa = divmod(selisih, 7)
        st.info(
            f"⏳ UAS **{nama_mk}** tinggal **{selisih} hari** lagi "
            f"({minggu} minggu {hari_sisa} hari), yaitu pada "
            f"{tanggal_lengkap(tgl_uas)}."
        )
    elif selisih > 0:
        st.warning(
            f"⏰ UAS **{nama_mk}** tinggal **{selisih} hari** lagi "
            f"({tanggal_lengkap(tgl_uas)}). Saatnya persiapan serius!"
        )
    elif selisih == 0:
        st.warning(
            f"🔔 Hari ini adalah **hari UAS** {nama_mk}! "
            "Semangat dan semoga lancar mengerjakan."
        )
    else:
        st.error(
            f"📅 UAS **{nama_mk}** sudah lewat **{abs(selisih)} hari** yang lalu "
            f"({tanggal_lengkap(tgl_uas)})."
        )

# =====================================================================
# 3. Perhitungan dan evaluasi kehadiran
# =====================================================================
tidak_hadir = berlangsung - hadir
sisa = total - berlangsung  # pertemuan yang belum berlangsung
persen = hadir / total * 100  # persentase terhadap total pertemuan semester
persen_maks = (hadir + sisa) / total * 100  # jika hadir di semua sisa pertemuan
min_hadir = (syarat * total + 99) // 100  # pembulatan ke atas tanpa float
kurang = max(0, min_hadir - hadir)  # pertemuan lagi yang harus dihadiri
kuota_absen = min(sisa, max(0, total - min_hadir - tidak_hadir))
memenuhi = hadir >= min_hadir

st.subheader("📊 Evaluasi Kehadiran")

with st.container(border=True):
    st.markdown(f"**{nama_mk}**")

    m1, m2, m3 = st.columns(3)
    m1.metric(
        "Persentase kehadiran",
        f"{persen:.1f}%",
        delta=f"{persen - syarat:+.1f}% dari batas",
    )
    m2.metric("Hadir", f"{hadir}/{total}")
    m3.metric("Tidak hadir", f"{tidak_hadir}")

    n1, n2, n3 = st.columns(3)
    n1.metric("Minimal hadir", f"{min_hadir}")
    n2.metric("Masih perlu hadir", f"{kurang}")
    n3.metric("Sisa kuota absen", f"{kuota_absen}")

    st.caption("Semua angka di atas dalam satuan pertemuan, kecuali persentase.")

    st.progress(
        min(persen / 100, 1.0),
        text=f"Kehadiran {persen:.1f}% dari batas minimal {syarat}%",
    )

    if memenuhi:
        st.success(
            f"✅ **MEMENUHI SYARAT** ikut UAS. Kehadiranmu {persen:.1f}% "
            f"(batas minimal {syarat}%)."
        )
        if sisa > 0:
            st.info(
                f"Sisa kuota boleh tidak hadir: **{kuota_absen} pertemuan** "
                f"dari {sisa} pertemuan yang belum berlangsung."
            )
    elif kurang <= sisa:
        st.warning(
            f"⚠️ **BELUM MEMENUHI SYARAT** ({persen:.1f}% dari batas {syarat}%). "
            f"Kamu masih perlu hadir minimal **{kurang} pertemuan lagi** "
            f"dari {sisa} pertemuan yang tersisa."
        )
        if kuota_absen == 0:
            st.info("Kamu sudah tidak boleh absen lagi di sisa pertemuan.")
        else:
            st.info(
                f"Sisa kuota boleh tidak hadir: **{kuota_absen} pertemuan**."
            )
    else:
        if sisa == 0:
            detail = "Semua pertemuan sudah berlangsung."
        else:
            detail = (
                f"Walau hadir di semua {sisa} pertemuan yang tersisa, "
                f"kehadiran maksimalmu hanya {persen_maks:.1f}%."
            )
        st.error(
            f"❌ **TIDAK MEMENUHI SYARAT**. {detail} "
            "Segera konsultasikan dengan dosen atau bagian akademik."
        )

    st.progress(
        berlangsung / total,
        text=f"Progres semester: {berlangsung} dari {total} pertemuan",
    )

with st.expander("Lihat rincian perhitungan"):
    st.write(f"- Persentase kehadiran = {hadir} / {total} x 100 = **{persen:.1f}%**")
    st.write(f"- Tidak hadir = {berlangsung} - {hadir} = **{tidak_hadir}** pertemuan")
    st.write(f"- Pertemuan tersisa = {total} - {berlangsung} = **{sisa}** pertemuan")
    st.write(
        f"- Minimal hadir = {syarat}% x {total} (dibulatkan ke atas) "
        f"= **{min_hadir}** pertemuan"
    )
    st.write(f"- Masih perlu hadir = {min_hadir} - {hadir} = **{kurang}** pertemuan")
    st.write(f"- Kehadiran maksimal jika hadir terus = **{persen_maks:.1f}%**")

st.caption(
    "Aturan batas kehadiran bisa berbeda di tiap kampus atau dosen. "
    "Pastikan kembali ke aturan resmi kampusmu."
    )
    
