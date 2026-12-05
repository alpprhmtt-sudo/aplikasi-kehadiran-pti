import streamlit as st

st.set_page_config(page_title="Cek Kehadiran Kuliah", page_icon="📅")


def hitung(total, berjalan, hadir, izin, sakit, batas, izin_dihitung):
    efektif = hadir + (izin + sakit if izin_dihitung else 0)
    min_hadir = -(-(total * batas) // 100)  # pembulatan ke atas
    sisa = total - berjalan
    return {
        "alpa": berjalan - hadir - izin - sakit,
        "efektif": efektif,
        "sisa": sisa,
        "persen": efektif / berjalan * 100 if berjalan else 0.0,
        "min_hadir": min_hadir,
        "kurang": max(0, min_hadir - efektif),
        "maks": efektif + sisa,
    }


st.title("📅 Cek Kehadiran Kuliah")
st.write(
    "Cari tahu apakah kehadiranmu cukup untuk ikut UAS. "
    "Isi data di bawah ini, hasilnya langsung muncul."
)

with st.expander("Cara pakai"):
    st.write(
        "1. Isi jumlah pertemuan satu semester dan yang sudah berlangsung.\n"
        "2. Isi berapa kali kamu hadir, izin, dan sakit.\n"
        "3. Atur batas minimal kehadiran sesuai aturan kampusmu.\n"
        "4. Baca hasilnya di bagian bawah."
    )

st.header("1. Isi Data")
matkul = st.text_input("Nama mata kuliah (boleh dikosongkan)")

total = st.number_input(
    "Total pertemuan dalam satu semester", min_value=1, value=16, step=1,
    help="Biasanya 14 atau 16 pertemuan.",
)
berjalan = st.number_input(
    "Pertemuan yang sudah berlangsung", min_value=0, value=8, step=1
)
hadir = st.number_input("Berapa kali kamu hadir?", min_value=0, value=6, step=1)
izin = st.number_input("Berapa kali izin?", min_value=0, value=1, step=1)
sakit = st.number_input("Berapa kali sakit?", min_value=0, value=0, step=1)

batas = st.slider(
    "Batas minimal kehadiran (%)", 50, 100, 75, 5,
    help="Umumnya 75%. Cek aturan kampusmu.",
)
izin_dihitung = st.checkbox(
    "Hitung izin dan sakit sebagai hadir",
    help="Centang jika kampusmu menganggap izin dan sakit sebagai kehadiran.",
)

# Validasi input
if berjalan > total:
    st.error("Pertemuan yang sudah berlangsung tidak boleh lebih besar dari total pertemuan.")
    st.stop()
if hadir + izin + sakit > berjalan:
    st.error("Jumlah hadir + izin + sakit tidak boleh lebih besar dari pertemuan yang sudah berlangsung.")
    st.stop()

h = hitung(total, berjalan, hadir, izin, sakit, batas, izin_dihitung)

st.divider()
st.header("2. Hasil")
if matkul:
    st.subheader(matkul)

c1, c2, c3 = st.columns(3)
c1.metric("Kehadiran", f"{h['persen']:.1f}%")
c2.metric("Alpa", h["alpa"], help="Tidak hadir tanpa keterangan")
c3.metric("Sisa pertemuan", h["sisa"])

st.progress(min(h["persen"] / 100, 1.0))

st.write(
    f"Kamu sudah hadir **{h['efektif']}** dari **{berjalan}** pertemuan yang berlangsung. "
    f"Agar boleh ikut UAS, kamu perlu hadir minimal **{h['min_hadir']}** dari "
    f"**{total}** pertemuan ({batas}%)."
)

if h["efektif"] >= h["min_hadir"]:
    st.success("✅ Aman! Kehadiranmu sudah cukup, kamu boleh ikut UAS.")
elif h["maks"] >= h["min_hadir"]:
    st.warning(
        f"⚠️ Belum cukup. Kamu harus hadir minimal {h['kurang']} kali lagi dari "
        f"{h['sisa']} pertemuan yang tersisa. "
        f"Kamu hanya boleh tidak hadir maksimal {h['sisa'] - h['kurang']} kali lagi."
    )
else:
    st.error(
        f"❌ Sayang sekali, kehadiranmu tidak cukup. Walau hadir di semua {h['sisa']} "
        f"pertemuan yang tersisa, kehadiran maksimalmu hanya "
        f"{h['maks'] / total * 100:.1f}% (butuh {batas}%)."
    )

st.caption("Aturan kehadiran tiap kampus bisa berbeda. Cek buku pedoman akademik.")
 
