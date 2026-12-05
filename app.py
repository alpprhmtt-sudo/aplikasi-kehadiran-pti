import html
from datetime import date, datetime, timedelta, timezone

import streamlit as st

# =====================================================================
# Aplikasi Penghitung Persentase Kehadiran Kuliah dan Syarat Ikut UAS
# (Countdown) - Python + Streamlit
# Tema: warna cerah, kontras tinggi, dan nyaman di mode terang maupun gelap
# =====================================================================

st.set_page_config(
    page_title="Kehadiran Kuliah dan Syarat UAS",
    page_icon="🎓",
    layout="centered",
)

JUDUL = "Aplikasi Penghitung Persentase Kehadiran Kuliah dan Syarat Ikut UAS (Countdown)"

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, .stApp,
.stApp :is(p, label, li, input, textarea, button, h1, h2, h3, h4, small),
[class*="pk-"] {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', system-ui, sans-serif;
}
.stApp {
    background-image:
        radial-gradient(900px 400px at 100% 0%, rgba(124, 58, 237, 0.10), transparent 60%),
        radial-gradient(700px 360px at 0% 35%, rgba(13, 148, 136, 0.08), transparent 60%);
}
.block-container {padding-top: 3rem; padding-bottom: 3rem;}
footer {visibility: hidden;}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius: 16px;}

/* ---------- Hero + countdown ---------- */
.pk-hero {
    position: relative; overflow: hidden;
    border-radius: 24px; padding: 26px 24px 24px; margin-bottom: 8px;
    color: #FFFFFF;
    background: linear-gradient(135deg, #2E2A8C 0%, #5B2FD1 55%, #0F766E 100%);
}
.pk-hero--soon {background: linear-gradient(135deg, #7C1D6F 0%, #B4231F 60%, #C2410C 100%);}
.pk-hero--past {background: linear-gradient(135deg, #374151 0%, #1F2937 100%);}
.pk-hero::after {
    content: ""; position: absolute; right: -70px; top: -70px;
    width: 230px; height: 230px; border-radius: 50%;
    background: rgba(255, 255, 255, 0.10); z-index: 0; pointer-events: none;
}
.pk-hero > * {position: relative; z-index: 1;}
.pk-hero-title {font-size: 1.05rem; font-weight: 700; line-height: 1.45; max-width: 34em; color: #FFFFFF;}
.pk-hero-count {margin-top: 18px;}
.pk-num {display: block; font-size: clamp(3.6rem, 16vw, 5.6rem); font-weight: 800; line-height: 1; color: #FFD166;}
.pk-word {display: block; font-size: clamp(2.4rem, 11vw, 3.6rem); font-weight: 800; line-height: 1.1; color: #FFD166;}
.pk-hero-unit {display: block; margin-top: 6px; font-size: 1.15rem; font-weight: 600; color: #FFFFFF;}
.pk-hero-note {margin-top: 4px; font-size: 0.95rem; color: #F1EFFF;}
.pk-chips {display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px;}
.pk-chip {
    background: rgba(255, 255, 255, 0.18); border-radius: 999px;
    padding: 6px 14px; font-size: 0.9rem; font-weight: 600; color: #FFFFFF;
}

/* ---------- Judul bagian ---------- */
.pk-section {
    display: flex; align-items: center; gap: 10px;
    margin: 26px 0 10px; font-size: 1.25rem; font-weight: 800;
}
.pk-bar {display: block; width: 6px; height: 1.4em; border-radius: 3px;}

/* ---------- Status ---------- */
.pk-status {
    display: flex; gap: 14px; align-items: flex-start;
    border-radius: 18px; padding: 18px 20px; margin: 4px 0 14px; color: #FFFFFF;
}
.pk-status-icon {font-size: 2rem; line-height: 1;}
.pk-status-title {font-size: 1.2rem; font-weight: 800; line-height: 1.3; color: #FFFFFF;}
.pk-status-text {margin-top: 4px; font-size: 1rem; line-height: 1.5; color: #FFFFFF;}
.pk-ok {background: #047857;}
.pk-mid {background: #B45309;}
.pk-bad {background: #B91C1C;}

/* ---------- Meter persentase ---------- */
.pk-meter {
    border: 1px solid rgba(127, 127, 127, 0.35);
    border-radius: 18px; padding: 18px 18px 16px; margin: 0 0 14px;
}
.pk-meter-head {display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 12px;}
.pk-meter-value {font-size: 2.4rem; font-weight: 800; line-height: 1.1;}
.pk-meter-label {font-size: 0.95rem; font-weight: 500;}
.pk-track {
    position: relative; height: 18px; margin-top: 16px;
    border-radius: 999px; background: rgba(127, 127, 127, 0.25);
}
.pk-track-sm {height: 8px; margin-top: 8px;}
.pk-fill {height: 100%; border-radius: 999px;}
.pk-mark {
    position: absolute; top: -6px; bottom: -6px; width: 3px; margin-left: -1.5px;
    border-radius: 2px; background: currentColor;
}
.pk-scale {position: relative; height: 1.5em; margin-top: 12px; font-size: 0.85rem; font-weight: 600;}
.pk-scale span {position: absolute; top: 0; white-space: nowrap;}
.pk-sem-label {margin-top: 16px; font-size: 0.9rem; font-weight: 500;}

/* ---------- Kartu angka ---------- */
.pk-grid {display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;}
@media (min-width: 640px) {
    .pk-grid {grid-template-columns: repeat(3, minmax(0, 1fr));}
}
.pk-card {border-radius: 16px; padding: 14px 16px 16px; color: #111827; border-top: 5px solid;}
.pk-card-label {font-size: 0.9rem; font-weight: 700; color: #374151;}
.pk-card-value {font-size: 2.1rem; font-weight: 800; line-height: 1.15; margin-top: 2px; color: #111827;}
.pk-card-sub {font-size: 0.85rem; line-height: 1.35; color: #4B5563;}
</style>
"""

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]

# (warna latar pastel, warna garis atas)
WARNA = {
    "hijau": ("#DCFCE7", "#15803D"),
    "mawar": ("#FFE4E6", "#BE123C"),
    "indigo": ("#E0E7FF", "#4338CA"),
    "langit": ("#E0F2FE", "#0369A1"),
    "kuning": ("#FEF3C7", "#B45309"),
    "tosca": ("#CCFBF1", "#0F766E"),
}


def tampil(kode_html: str, wadah=None) -> None:
    """Tampilkan HTML. Semua baris digabung jadi satu baris supaya
    Markdown tidak salah membaca spasi/baris kosong sebagai blok kode."""
    satu_baris = " ".join(b.strip() for b in kode_html.splitlines() if b.strip())
    (st if wadah is None else wadah).markdown(satu_baris, unsafe_allow_html=True)


def judul_bagian(teks: str, warna: str) -> None:
    tampil(
        f'<div class="pk-section" role="heading" aria-level="2">'
        f'<span class="pk-bar" style="background:{warna}"></span>{teks}</div>'
    )


def kartu(label: str, nilai: str, keterangan: str, kunci_warna: str) -> str:
    latar, garis = WARNA[kunci_warna]
    return (
        f'<div class="pk-card" style="background:{latar};border-top-color:{garis}">'
        f'<div class="pk-card-label">{label}</div>'
        f'<div class="pk-card-value">{nilai}</div>'
        f'<div class="pk-card-sub">{keterangan}</div></div>'
    )


def tanggal_lengkap(d: date) -> str:
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def hari_ini_wib() -> date:
    """Tanggal hari ini menurut WIB (UTC+7), supaya countdown akurat
    walaupun server Streamlit Cloud memakai zona waktu UTC."""
    return datetime.now(timezone(timedelta(hours=7))).date()


tampil(CSS)

# Tempat hero (diisi setelah data di bawah dibaca)
tempat_hero = st.empty()

# =====================================================================
# 1. Input data
# =====================================================================
judul_bagian("Isi data mata kuliah", "#4338CA")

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

    syarat = kol4.number_input(
        "Batas minimal kehadiran untuk ikut UAS (%)",
        min_value=0,
        max_value=100,
        value=75,
        step=1,
        help="Umumnya 75%. Sesuaikan dengan aturan kampusmu.",
    )
    syarat = int(syarat)

    tgl_uas = st.date_input(
        "Tanggal pelaksanaan UAS",
        value=hari_ini_wib() + timedelta(days=30),
        format="DD/MM/YYYY",
    )

# =====================================================================
# 2. Perhitungan
# =====================================================================
tidak_hadir = berlangsung - hadir
sisa = total - berlangsung  # pertemuan yang belum berlangsung
persen = hadir / total * 100  # persentase terhadap total pertemuan semester
persen_maks = (hadir + sisa) / total * 100  # jika hadir di semua sisa pertemuan
min_hadir = (syarat * total + 99) // 100  # pembulatan ke atas tanpa float
kurang = max(0, min_hadir - hadir)  # pertemuan lagi yang harus dihadiri
kuota_absen = min(sisa, max(0, total - min_hadir - tidak_hadir))
memenuhi = hadir >= min_hadir

selisih = (tgl_uas - hari_ini_wib()).days  # countdown (hari)

# =====================================================================
# 3. Hero + countdown (ditampilkan di bagian paling atas)
# =====================================================================
nama_aman = html.escape(nama_mk)

if selisih > 0:
    angka = f'<span class="pk-num">{selisih}</span>'
    satuan = "hari lagi menuju UAS"
    if selisih >= 7:
        minggu, sisa_hari = divmod(selisih, 7)
        catatan = (
            f"Setara {minggu} minggu {sisa_hari} hari."
            if sisa_hari
            else f"Tepat {minggu} minggu lagi."
        )
    else:
        catatan = "Saatnya persiapan serius."
elif selisih == 0:
    angka = '<span class="pk-word">Hari H!</span>'
    satuan = "UAS dilaksanakan hari ini"
    catatan = "Semangat dan semoga lancar mengerjakan."
else:
    angka = f'<span class="pk-num">{abs(selisih)}</span>'
    satuan = "hari sejak UAS dilaksanakan"
    catatan = "Tanggal UAS sudah lewat."

if 0 <= selisih <= 7:
    kelas_hero = "pk-hero pk-hero--soon"
elif selisih < 0:
    kelas_hero = "pk-hero pk-hero--past"
else:
    kelas_hero = "pk-hero"

tampil(
    f"""
    <section class="{kelas_hero}" aria-label="Countdown menuju UAS">
    <div class="pk-hero-title" role="heading" aria-level="1">{JUDUL}</div>
    <div class="pk-hero-count" role="status">{angka}<span class="pk-hero-unit">{satuan}</span></div>
    <div class="pk-hero-note">{catatan}</div>
    <div class="pk-chips">
    <span class="pk-chip">📚 {nama_aman}</span>
    <span class="pk-chip">🗓️ {tanggal_lengkap(tgl_uas)}</span>
    </div>
    </section>
    """,
    tempat_hero,
)

# =====================================================================
# 4. Hasil evaluasi kehadiran
# =====================================================================
judul_bagian("Hasil kehadiran", "#0F766E")

if memenuhi:
    kelas_status, ikon, judul_status = "pk-ok", "✅", "Kamu memenuhi syarat ikut UAS"
    isi_status = f"Kehadiranmu {persen:.1f}%, sudah mencapai batas minimal {syarat}%."
    if sisa > 0:
        isi_status += (
            f" Sisa kuota boleh tidak hadir: {kuota_absen} dari "
            f"{sisa} pertemuan yang belum berlangsung."
        )
    warna_isi = "linear-gradient(90deg, #059669, #34D399)"
elif kurang <= sisa:
    kelas_status, ikon = "pk-mid", "⚠️"
    judul_status = "Belum memenuhi syarat, tapi masih bisa dikejar"
    isi_status = (
        f"Kehadiranmu {persen:.1f}% dari batas minimal {syarat}%. "
        f"Hadir minimal {kurang} pertemuan lagi dari {sisa} pertemuan yang tersisa."
    )
    if kuota_absen == 0:
        isi_status += " Kamu sudah tidak boleh absen lagi."
    else:
        isi_status += f" Sisa kuota boleh tidak hadir: {kuota_absen} pertemuan."
    warna_isi = "linear-gradient(90deg, #D97706, #FBBF24)"
else:
    kelas_status, ikon, judul_status = "pk-bad", "❌", "Tidak memenuhi syarat ikut UAS"
    if sisa == 0:
        detail = "Semua pertemuan sudah berlangsung."
    else:
        detail = (
            f"Walau hadir di semua {sisa} pertemuan yang tersisa, "
            f"kehadiran maksimalmu hanya {persen_maks:.1f}%."
        )
    isi_status = f"{detail} Segera konsultasikan dengan dosen atau bagian akademik."
    warna_isi = "linear-gradient(90deg, #DC2626, #F87171)"

tampil(
    f"""
    <div class="pk-status {kelas_status}" role="status">
    <div class="pk-status-icon" aria-hidden="true">{ikon}</div>
    <div>
    <div class="pk-status-title">{judul_status}</div>
    <div class="pk-status-text">{isi_status}</div>
    </div>
    </div>
    """
)

lebar_isi = min(persen, 100)
lebar_semester = berlangsung / total * 100
posisi_label = min(max(syarat, 14), 86)

tampil(
    f"""
    <div class="pk-meter">
    <div class="pk-meter-head">
    <span class="pk-meter-value">{persen:.1f}%</span>
    <span class="pk-meter-label">kehadiran dari total {total} pertemuan</span>
    </div>
    <div class="pk-track" role="progressbar" aria-valuemin="0" aria-valuemax="100"
    aria-valuenow="{persen:.1f}" aria-label="Persentase kehadiran">
    <div class="pk-fill" style="width:{lebar_isi:.1f}%;background:{warna_isi}"></div>
    <div class="pk-mark" style="left:{syarat}%"></div>
    </div>
    <div class="pk-scale" aria-hidden="true">
    <span style="left:0">0%</span>
    <span style="left:{posisi_label}%;transform:translateX(-50%)">batas {syarat}%</span>
    <span style="right:0">100%</span>
    </div>
    <div class="pk-sem-label">Progres semester: {berlangsung} dari {total} pertemuan sudah berlangsung</div>
    <div class="pk-track pk-track-sm" role="progressbar" aria-valuemin="0" aria-valuemax="100"
    aria-valuenow="{lebar_semester:.0f}" aria-label="Progres semester">
    <div class="pk-fill" style="width:{lebar_semester:.1f}%;background:linear-gradient(90deg,#0D9488,#2DD4BF)"></div>
    </div>
    </div>
    """
)

kartu_html = "".join(
    [
        kartu("Hadir", f"{hadir}", f"dari {total} pertemuan semester", "hijau"),
        kartu("Tidak hadir", f"{tidak_hadir}", f"dari {berlangsung} pertemuan berlangsung", "mawar"),
        kartu("Pertemuan tersisa", f"{sisa}", "yang belum berlangsung", "indigo"),
        kartu("Minimal hadir", f"{min_hadir}", f"pertemuan agar mencapai {syarat}%", "langit"),
        kartu(
            "Masih perlu hadir",
            f"{kurang}",
            "pertemuan lagi" if kurang > 0 else "sudah tercukupi",
            "kuning",
        ),
        kartu("Sisa kuota absen", f"{kuota_absen}", "pertemuan boleh tidak hadir", "tosca"),
    ]
)
tampil(f'<div class="pk-grid">{kartu_html}</div>')

# =====================================================================
# 5. Rincian perhitungan (untuk dijelaskan saat video demo)
# =====================================================================
st.write("")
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
    st.write(f"- Countdown = tanggal UAS - hari ini (WIB) = **{selisih}** hari")

st.caption(
    "Aturan batas kehadiran bisa berbeda di tiap kampus atau dosen. "
    "Pastikan kembali ke aturan resmi kampusmu."
    )
    
