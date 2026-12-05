import base64
import html

import plotly.graph_objects as go
import streamlit as st

BIRU, BIRU_MUDA, NAVY = "#2563EB", "#60A5FA", "#0F2A5C"

st.set_page_config(page_title="Cek Kehadiran Kuliah", page_icon="🎓")

CSS = """
<style>
.stApp{background:#F3F7FF;color:#0F172A}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:760px;padding-top:1.5rem}
h1,h2,h3,[data-testid="stWidgetLabel"] p,[data-testid="stCheckbox"] p{color:#0F172A !important}
[data-testid="stCaptionContainer"]{color:#475569 !important}
div[data-baseweb="input"],div[data-baseweb="input"]>div,div[data-baseweb="base-input"]{background:#fff !important}
input{color:#0F172A !important;-webkit-text-fill-color:#0F172A !important}
[data-testid="stNumberInput"] button{background:#EFF6FF !important;color:#1D4ED8 !important}
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border-radius:16px;border-color:#DBEAFE}
button[data-baseweb="tab"] p{color:#1E3A8A !important;font-weight:600}
.hero{display:flex;align-items:center;justify-content:space-between;gap:12px;
 background:linear-gradient(135deg,#1D4ED8,#3B82F6);border-radius:20px;padding:22px;
 box-shadow:0 8px 24px rgba(29,78,216,.25);margin-bottom:16px}
.hero-title{font-size:1.6rem;font-weight:800;color:#fff;line-height:1.2}
.hero-sub{font-size:.9rem;color:#DBEAFE;margin-top:6px}
.hero-img{width:110px;height:auto;flex-shrink:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:14px 0}
.card{background:#fff;border:1px solid #DBEAFE;border-radius:16px;padding:14px 16px;
 box-shadow:0 4px 14px rgba(37,99,235,.08)}
.lbl{font-size:.8rem;color:#64748B}
.val{font-size:1.8rem;font-weight:800;color:#1D4ED8}
.sub{font-size:.75rem;color:#64748B}
.bar{position:relative;height:14px;background:#DBEAFE;border-radius:99px;margin:12px 0 6px}
.fill{height:100%;background:linear-gradient(90deg,#2563EB,#60A5FA);border-radius:99px}
.mark{position:absolute;top:-4px;width:3px;height:22px;background:#0F2A5C;border-radius:2px}
.status{border-radius:14px;padding:14px 16px;margin:12px 0;border-left:6px solid;font-size:.95rem}
.ok{background:#ECFDF5;border-color:#22C55E;color:#166534}
.warn{background:#FFFBEB;border-color:#F59E0B;color:#92400E}
.bad{background:#FEF2F2;border-color:#EF4444;color:#991B1B}
.foot{text-align:center;color:#64748B;font-size:.75rem;margin-top:18px}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def ilustrasi():
    kotak = ""
    for j in range(3):
        for i in range(4):
            warna = BIRU if (i + j) % 3 == 0 else "#DBEAFE"
            kotak += (
                f'<rect x="{34 + i * 22}" y="{62 + j * 18}" width="14" height="10" '
                f'rx="3" fill="{warna}"/>'
            )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 140">'
        '<rect x="20" y="25" width="104" height="92" rx="12" fill="#fff"/>'
        '<path d="M20 37a12 12 0 0 1 12-12h80a12 12 0 0 1 12 12v14H20z" fill="#BFDBFE"/>'
        '<rect x="44" y="14" width="8" height="22" rx="4" fill="#1E3A8A"/>'
        '<rect x="92" y="14" width="8" height="22" rx="4" fill="#1E3A8A"/>'
        + kotak
        + '<circle cx="122" cy="102" r="26" fill="#22C55E"/>'
        '<path d="M109 102l9 9 16-18" stroke="#fff" stroke-width="7" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )
    return base64.b64encode(svg.encode()).decode()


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


def kartu(ikon, label, nilai, sub):
    return (
        f'<div class="card"><div class="lbl">{ikon} {label}</div>'
        f'<div class="val">{nilai}</div><div class="sub">{sub}</div></div>'
    )


def tampil_status(kelas, judul, teks):
    st.markdown(
        f'<div class="status {kelas}"><b>{judul}</b><br>{teks}</div>',
        unsafe_allow_html=True,
    )


def gaya_grafik(fig, tinggi):
    fig.update_layout(
        height=tinggi,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#0F172A"),
    )
    return fig


# ---------- Header ----------
st.markdown(
    '<div class="hero"><div><div class="hero-title">Cek Kehadiran Kuliah</div>'
    '<div class="hero-sub">Pantau persentase kehadiran dan pastikan syarat ikut UAS '
    "terpenuhi.</div></div>"
    f'<img class="hero-img" src="data:image/svg+xml;base64,{ilustrasi()}"></div>',
    unsafe_allow_html=True,
)

# ---------- Input ----------
with st.container(border=True):
    st.subheader("📝 Data Kehadiran")
    matkul = st.text_input(
        "Mata kuliah (opsional)", placeholder="Contoh: Pengantar Teknologi Informasi"
    )
    c1, c2 = st.columns(2)
    total = c1.number_input("Total pertemuan semester", min_value=1, value=16, step=1)
    berjalan = c2.number_input("Pertemuan sudah berjalan", min_value=0, value=8, step=1)
    c3, c4, c5 = st.columns(3)
    hadir = c3.number_input("Hadir", min_value=0, value=6, step=1)
    izin = c4.number_input("Izin", min_value=0, value=1, step=1)
    sakit = c5.number_input("Sakit", min_value=0, value=0, step=1)
    batas = st.slider("Batas minimal kehadiran (%)", 50, 100, 75, 5)
    izin_dihitung = st.checkbox("Izin dan sakit dihitung sebagai hadir", value=False)

# ---------- Validasi ----------
if berjalan > total:
    st.error("Pertemuan yang sudah berjalan tidak boleh melebihi total pertemuan.")
    st.stop()
if hadir + izin + sakit > berjalan:
    st.error("Hadir + izin + sakit tidak boleh melebihi pertemuan yang sudah berjalan.")
    st.stop()

h = hitung(total, berjalan, hadir, izin, sakit, batas, izin_dihitung)

# ---------- Hasil ----------
if matkul:
    st.subheader(f"📘 {html.escape(matkul)}")

st.markdown(
    '<div class="grid">'
    + kartu("📊", "Kehadiran", f"{h['persen']:.1f}%", f"dari {berjalan} pertemuan")
    + kartu("✅", "Hadir efektif", h["efektif"], f"minimal {h['min_hadir']}")
    + kartu("❌", "Alpa", h["alpa"], "tanpa keterangan")
    + kartu("📅", "Sisa pertemuan", h["sisa"], f"dari {total} total")
    + "</div>",
    unsafe_allow_html=True,
)

st.markdown(
    f'<div class="bar"><div class="fill" style="width:{min(h["persen"], 100):.1f}%"></div>'
    f'<div class="mark" style="left:{batas}%"></div></div>',
    unsafe_allow_html=True,
)
st.caption(
    f"Garis tebal = batas {batas}% (hadir minimal {h['min_hadir']} dari {total} pertemuan)."
)

if h["efektif"] >= h["min_hadir"]:
    tampil_status("ok", "✅ Syarat terpenuhi", "Kamu berhak mengikuti UAS.")
elif h["maks"] >= h["min_hadir"]:
    tampil_status(
        "warn",
        "⚠️ Belum memenuhi syarat",
        f"Hadir minimal {h['kurang']} lagi dari {h['sisa']} pertemuan tersisa "
        f"(boleh tidak hadir maksimal {h['sisa'] - h['kurang']}).",
    )
else:
    tampil_status(
        "bad",
        "❌ Tidak memenuhi syarat",
        f"Walau hadir di semua {h['sisa']} pertemuan tersisa, kehadiran maksimal "
        f"hanya {h['maks'] / total * 100:.1f}% (butuh {batas}%).",
    )

# ---------- Grafik ----------
tab1, tab2 = st.tabs(["📈 Komposisi", "🎯 Proyeksi"])

with tab1:
    donat = go.Figure(
        go.Pie(
            labels=["Hadir", "Izin", "Sakit", "Alpa", "Belum berjalan"],
            values=[hadir, izin, sakit, h["alpa"], h["sisa"]],
            hole=0.62,
            sort=False,
            textinfo="value",
            marker=dict(colors=[BIRU, BIRU_MUDA, "#BFDBFE", "#EF4444", "#E2E8F0"]),
        )
    )
    donat.update_layout(
        legend=dict(orientation="h", y=-0.05),
        annotations=[
            dict(text=f"<b>{h['persen']:.0f}%</b>", x=0.5, y=0.5, showarrow=False,
                 font=dict(size=28, color=NAVY))
        ],
    )
    st.plotly_chart(gaya_grafik(donat, 340))

with tab2:
    nama = ["Saat ini", "Proyeksi maksimal", "Batas minimal"]
    nilai = [h["persen"], h["maks"] / total * 100, float(batas)]
    batang = go.Figure(
        go.Bar(
            x=nilai,
            y=nama,
            orientation="h",
            marker_color=[BIRU, BIRU_MUDA, NAVY],
            text=[f"{v:.1f}%" for v in nilai],
            textposition="outside",
        )
    )
    batang.update_xaxes(range=[0, 115], showgrid=False, ticksuffix="%")
    batang.update_yaxes(autorange="reversed")
    st.plotly_chart(gaya_grafik(batang, 260))
    st.caption("Proyeksi maksimal = jika kamu hadir di semua pertemuan yang tersisa.")

st.markdown(
    '<div class="foot">Aturan batas kehadiran tiap kampus bisa berbeda. '
    "Cek buku pedoman akademik.</div>",
    unsafe_allow_html=True,
)
