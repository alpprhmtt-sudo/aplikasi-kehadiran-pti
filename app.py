import streamlit as st

st.set_page_config(
    page_title="Kalkulator Kehadiran Mahasiswa",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Kalkulator Kehadiran Mahasiswa")
st.write("Hitung persentase kehadiran dan cek syarat mengikuti UAS.")

st.divider()

st.subheader("Masukkan Data Kehadiran")

total = st.number_input(
    "Total pertemuan kuliah",
    min_value=1,
    step=1,
    value=16
)

hadir = st.number_input(
    "Jumlah kehadiran",
    min_value=0,
    max_value=int(total),
    step=1,
    value=14
)

syarat = st.number_input(
    "Minimal persentase kehadiran (%)",
    min_value=1,
    max_value=100,
    value=75
)

if st.button("Hitung Kehadiran", use_container_width=True):

    persentase = (hadir / total) * 100
    tidak_hadir = total - hadir

    st.divider()
    st.subheader("Hasil Perhitungan")

    st.metric(
        "Persentase Kehadiran",
        f"{persentase:.2f}%"
    )

    st.metric(
        "Jumlah Tidak Hadir",
        f"{tidak_hadir} pertemuan"
    )

    st.progress(min(persentase / 100, 1.0))

    if persentase >= syarat:
        st.success(
            "SELAMAT! Kamu memenuhi syarat mengikuti UAS."
        )
    else:
        st.error(
            "MAAF, kamu belum memenuhi syarat mengikuti UAS."
        )

    maksimal_absen = total - (total * syarat / 100)

    st.info(
        f"Maksimal ketidakhadiran berdasarkan syarat "
        f"{syarat}% adalah {int(maksimal_absen)} pertemuan."
    )

st.divider()

st.caption("Aplikasi PTI - Kalkulator Kehadiran Mahasiswa")
  
