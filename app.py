import pathlib
import numpy as np
import pandas as pd
import altair as alt
import streamlit as st

# Pastikan tema terang aktif (butuh restart sekali jika file ini baru dibuat)
try:
    _cfg = pathlib.Path(__file__).parent / ".streamlit" / "config.toml"
    if not _cfg.exists():
        _cfg.parent.mkdir(exist_ok=True)
        _cfg.write_text('[theme]\nbase = "light"\nprimaryColor = "#2F5FC4"\nbackgroundColor = "#E1EDFF"\n'
                        'secondaryBackgroundColor = "#FFFFFF"\ntextColor = "#0F2A5C"\n')
except Exception:
    pass

st.set_page_config(page_title="SPK Fasilitas Kampus - SAW", page_icon="🏫", layout="wide")

# ================================================================ CSS
st.markdown("""
<style>
:root {--navy:#0F2A5C; --blue:#2F5FC4; --light:#E1EDFF; --soft:#BBD5FF; --line:#D3E3FF;}
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {background:var(--light) !important;}
[data-testid="stHeader"] {background:transparent !important;}
#MainMenu, footer, [data-testid="stDecoration"], [data-testid="stAppDeployButton"], [data-testid="stMainMenu"],
[data-testid="stToolbarActions"], [data-testid="stStatusWidget"] {display:none !important;}
/* tombol buka-tutup panel kiri harus selalu terlihat */
[data-testid="stToolbar"], [data-testid="stHeader"] {visibility:visible !important;}
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"] {
  display:flex !important; visibility:visible !important; opacity:1 !important; z-index:999999;
  background:#17305E !important; border-radius:12px; padding:4px; margin:10px 0 0 10px;
  box-shadow:0 4px 12px rgba(30,58,138,.3);}
[data-testid="stExpandSidebarButton"] *, [data-testid="stSidebarCollapsedControl"] * {color:#FFFFFF !important; fill:#FFFFFF !important;}
[data-testid="stSidebarCollapseButton"] button {color:#FFFFFF !important;}
.block-container {padding:3.2rem 2.5rem 6rem 2.5rem !important; max-width:1250px;}
html, body, p, label, li, h1, h2, h3, h4, h5, span, div {color:var(--navy);}
h1,h2,h3,h4 {font-weight:800 !important; letter-spacing:-.01em;}
.stApp [data-testid="stMarkdownContainer"] p {color:var(--navy);}

/* ---------- Sidebar (mengikuti referensi) ---------- */
[data-testid="stSidebar"] {background:#17305E !important;}
[data-testid="stSidebar"] * {color:#FFFFFF !important;}
[data-testid="stSidebar"] .block-container {padding:1rem !important;}
.side-logo {font-size:2.6rem; margin-top:1.2rem;}
.side-title {font-size:1.35rem; font-weight:800; margin:.6rem 0 .2rem;}
.side-sub {font-size:.9rem; opacity:.7;}
.side-hr {border:none; border-top:1px solid rgba(255,255,255,.18); margin:1.4rem 0;}
.side-menu {font-size:.8rem; letter-spacing:.06em; opacity:.85; margin-bottom:.4rem; padding-left:.5rem;}
[data-testid="stSidebar"] [role="radiogroup"] {gap:.15rem;}
[data-testid="stSidebar"] [role="radiogroup"] label {padding:.55rem .8rem; border-radius:10px; width:100%; transition:all .2s;}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {background:rgba(255,255,255,.12); transform:translateX(4px);}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:rgba(255,255,255,.20); font-weight:700;}
[data-testid="stSidebar"] [role="radiogroup"] label p {font-size:1.02rem;}

/* ---------- Hero & kartu ---------- */
.hero {background:linear-gradient(135deg,#FFFFFF 55%,#D3E3FF); border-radius:22px; padding:28px 34px;
       box-shadow:0 6px 24px rgba(30,58,138,.12); border:1px solid var(--line); margin-bottom:22px;}
.eyebrow {font-size:.78rem; font-weight:800; letter-spacing:.14em; color:var(--blue) !important; text-transform:uppercase;}
.hero h1 {font-size:2.5rem !important; line-height:1.15; margin:.35rem 0 .6rem 0; color:var(--navy) !important;}
.hero p {font-size:1.05rem; opacity:.85; margin:0;}
.pagehead {margin-bottom:18px;}
.pagehead h1 {font-size:2rem !important; margin:.2rem 0 .3rem;}
.pagehead p {margin:0; opacity:.8; font-size:1rem;}
.card {background:#FFFFFF; border-radius:18px; padding:18px 22px; margin-bottom:16px;
       box-shadow:0 3px 14px rgba(30,58,138,.08); border:1px solid var(--line); transition:all .25s;}
.card:hover {transform:translateY(-3px); box-shadow:0 10px 26px rgba(30,58,138,.16);}
.card h4 {margin:0 0 .4rem 0; font-size:1.05rem;}
.kpi-label {font-size:.9rem; font-weight:700; opacity:.8;}
.kpi-val {font-size:2.2rem; font-weight:800; margin:.3rem 0 .1rem; color:var(--navy);}
.kpi-sub {font-size:.82rem; opacity:.7;}
.flow {text-align:center; min-height:128px;}
.flow .ic {font-size:1.9rem;}
.flow b {font-size:1.05rem; display:block; margin:.3rem 0;}
.flow span {font-size:.9rem; opacity:.8;}
.arrow {text-align:center; font-size:2rem; color:var(--blue) !important; padding-top:2.4rem;}
.section {font-size:1.5rem; font-weight:800; margin:1.4rem 0 .8rem;}
.step {display:inline-block; background:var(--blue); color:#FFFFFF !important; font-weight:700; border-radius:999px;
       padding:3px 14px; font-size:.85rem; margin:.6rem 0 .4rem;}
.rank-row {display:flex; align-items:center; gap:14px; margin:10px 0;}
.rank-row .medal {font-size:1.6rem; width:2rem; text-align:center;}
.rank-row .nm {width:3rem; font-weight:800;}
.rank-row .bar {flex:1; background:#EAF2FF; border-radius:999px; height:16px; overflow:hidden;}
.rank-row .bar div {height:100%; background:linear-gradient(90deg,#7FA8F5,#2F5FC4); border-radius:999px; transition:width .6s;}
.rank-row .sc {width:5rem; text-align:right; font-weight:700;}
.ok {background:#FFFFFF; border-left:6px solid var(--blue); padding:12px 16px; border-radius:12px; margin:10px 0;
     box-shadow:0 2px 8px rgba(30,58,138,.08);}
.bad {background:#FFFFFF; border-left:6px solid #C0392B; padding:12px 16px; border-radius:12px; color:#8B1A10 !important; margin:10px 0;}

/* ---------- Tabel: selalu putih ---------- */
.wrap {overflow-x:auto; border-radius:14px; box-shadow:0 3px 14px rgba(30,58,138,.08); margin-bottom:16px;
       border:1px solid var(--line); background:#FFFFFF;}
table.tbl {width:100%; border-collapse:collapse; background:#FFFFFF; font-size:.95rem;}
table.tbl th {background:var(--soft) !important; color:var(--navy) !important; padding:10px 14px; text-align:center;
              border-bottom:1px solid var(--line); font-weight:800;}
table.tbl td {background:#FFFFFF !important; color:var(--navy) !important; padding:9px 14px; text-align:center;
              border-bottom:1px solid #EEF4FF;}
table.tbl tr:hover td {background:#F2F7FF !important;}
table.tbl tr.top td {background:#E8F1FF !important; font-weight:800;}

/* ---------- Komponen input: terang ---------- */
input, textarea {background:#FFFFFF !important; color:var(--navy) !important;}
[data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="base-input"] {background:#FFFFFF !important; color:var(--navy) !important;}
[data-baseweb="popover"], [data-baseweb="popover"] *, [data-baseweb="menu"] {background:#FFFFFF !important; color:var(--navy) !important;}
[data-testid="stNumberInput"] button {background:#EAF2FF !important; color:var(--navy) !important;}
[data-testid="stExpander"] {background:#FFFFFF; border-radius:14px; border:1px solid var(--line);}
[data-testid="stDataFrame"], [data-testid="stDataEditor"], [data-testid="stDataFrameResizable"] {
  background:#FFFFFF !important; border-radius:14px; border:1px solid var(--line); overflow:hidden;
  --gdg-bg-cell:#FFFFFF; --gdg-bg-cell-medium:#F5F9FF; --gdg-bg-header:#BBD5FF; --gdg-bg-header-has-focus:#BBD5FF;
  --gdg-bg-header-hovered:#BBD5FF; --gdg-text-dark:#0F2A5C; --gdg-text-header:#0F2A5C; --gdg-text-medium:#0F2A5C;
  --gdg-border-color:#D3E3FF; --gdg-horizontal-border-color:#D3E3FF; --gdg-bg-bubble:#FFFFFF;}
.stTabs [data-baseweb="tab-list"] {gap:8px;}
.stTabs [data-baseweb="tab"] {background:#FFFFFF; border-radius:12px; padding:8px 18px; border:1px solid var(--line);}
.stTabs [aria-selected="true"] {background:var(--blue) !important; border-color:var(--blue);}
.stTabs [aria-selected="true"] p {color:#FFFFFF !important;}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {display:none;}
.stButton>button {background:var(--blue); color:#FFFFFF; border:none; border-radius:12px; padding:.5rem 1.2rem;
                  font-weight:700; transition:all .2s;}
.stButton>button:hover {background:#1E3A8A; color:#FFFFFF; transform:translateY(-2px); box-shadow:0 6px 14px rgba(30,58,138,.25);}
.stButton>button p {color:#FFFFFF !important;}
[data-testid="stSlider"] [role="slider"] {background:var(--blue) !important;}
[data-testid="stSlider"] div[data-testid="stThumbValue"] {color:var(--navy) !important;}
.stProgress > div > div {background:#FFFFFF !important;}
.stProgress > div > div > div {background:var(--blue) !important;}
</style>
""", unsafe_allow_html=True)

# ================================================================ Konstanta
CRIT = ["C1", "C2", "C3"]
CRIT_INFO = pd.DataFrame({
    "Kode": CRIT,
    "Kriteria": ["Frekuensi penggunaan", "Gangguan fungsi", "Biaya perbaikan"],
    "Jenis": ["Benefit", "Benefit", "Cost"],
    "Satuan": ["Orang/hari", "Skala 1–5", "Juta rupiah"]})
TYPE = dict(zip(CRIT_INFO["Kode"], CRIT_INFO["Jenis"]))
NAMA = dict(zip(CRIT_INFO["Kode"], CRIT_INFO["Kriteria"]))
DEFAULT_W = {"Bobot Awal": [0.35, 0.45, 0.20], "Bobot Alternatif": [0.20, 0.30, 0.50]}
SCEN = list(DEFAULT_W)
COLS = {"C1": "C1 - Frekuensi penggunaan (orang/hari)",
        "C2": "C2 - Gangguan fungsi (skala 1–5)",
        "C3": "C3 - Biaya perbaikan (juta Rp)"}
INIT = pd.DataFrame({"Alternatif": ["A", "B", "C"], "C1": [180, 120, 150], "C2": [3, 5, 4], "C3": [6, 4, 5]})
MANUAL = pd.DataFrame({
    "Alternatif": ["A", "B", "C"],
    "Skor Bobot Awal": [0.7533, 0.8833, 0.8117], "Peringkat Bobot Awal": [3, 1, 2],
    "Skor Bobot Alternatif": [0.7133, 0.9333, 0.8067], "Peringkat Bobot Alternatif": [3, 1, 2]})
MENUS = ["Dashboard", "Data Alternatif", "Kriteria dan Bobot", "Perhitungan SAW", "Hasil dan Perangkingan", "Pengujian"]

# ================================================================ State
st.session_state.setdefault("data", INIT.copy())
st.session_state.setdefault("menu", "Dashboard")
st.session_state.setdefault("ed_ver", 0)
for s in SCEN:
    for i, c in enumerate(CRIT):
        st.session_state.setdefault(f"w_{s}_{c}", DEFAULT_W[s][i])

def go(m):
    st.session_state.menu = m

def reset_w(s):
    for i, c in enumerate(CRIT):
        st.session_state[f"w_{s}_{c}"] = DEFAULT_W[s][i]

def reset_data():
    st.session_state.data = INIT.copy()
    st.session_state.ed_ver += 1

# ================================================================ Helper
def table(df, fmt=None, hl_first=False):
    if callable(fmt):
        fmt = {c: fmt for c in df.select_dtypes("number").columns}
    sty = df.style.format(fmt or {}, na_rep="-").hide(axis="index")
    sty = sty.set_table_attributes('class="tbl"')
    html = sty.to_html()
    if hl_first:
        html = html.replace("<tr>", '<tr class="top">', 2).replace('<tr class="top">', "<tr>", 1)
    st.markdown(f'<div class="wrap">{html}</div>', unsafe_allow_html=True)

def kpi(label, value, sub):
    st.markdown(f'<div class="card"><div class="kpi-label">{label}</div><div class="kpi-val">{value}</div>'
                f'<div class="kpi-sub">{sub}</div></div>', unsafe_allow_html=True)

def head(title, sub, eyebrow="SPK Fasilitas Kampus · Metode SAW"):
    st.markdown(f'<div class="pagehead"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{sub}</p></div>',
                unsafe_allow_html=True)

def weights(s):
    return pd.Series([float(st.session_state[f"w_{s}_{c}"]) for c in CRIT], index=CRIT)

def weight_ok(w):
    return abs(round(float(w.sum()), 6) - 1.0) < 1e-6

def validate(df):
    err = []
    if df is None or df.empty:
        return ["Data alternatif tidak boleh kosong."]
    for i, r in df.iterrows():
        n = i + 1
        nama = r["Alternatif"]
        if nama is None or (isinstance(nama, float) and np.isnan(nama)) or str(nama).strip() == "":
            err.append(f"Baris {n}: nama alternatif kosong.")
        for c in CRIT:
            v = r[c]
            if v is None or pd.isna(v):
                err.append(f"Baris {n}: nilai {c} kosong.")
                continue
            if isinstance(v, str):
                err.append(f"Baris {n}: nilai {c} harus berupa angka.")
                continue
            if c == "C2" and (float(v) != int(v) or not 1 <= v <= 5):
                err.append(f"Baris {n}: C2 harus bilangan bulat 1–5.")
            elif c != "C2" and v <= 0:
                err.append(f"Baris {n}: {c} harus lebih besar dari 0.")
    if df["Alternatif"].astype(str).str.strip().duplicated().any():
        err.append("Nama alternatif tidak boleh duplikat.")
    return err

def saw(df, w):
    X = df.set_index(df["Alternatif"].astype(str).str.strip())[CRIT].astype(float)
    R = pd.DataFrame(index=X.index, columns=CRIT, dtype=float)
    for c in CRIT:
        R[c] = X[c] / X[c].max() if TYPE[c] == "Benefit" else X[c].min() / X[c]
    W = w.reindex(CRIT)
    WR = R.mul(W, axis=1)
    V = WR.sum(axis=1)
    rank = V.rank(ascending=False, method="min").astype(int)
    return X, R, WR, V, rank

def result_df(df, s):
    _, _, _, V, rank = saw(df, weights(s))
    return pd.DataFrame({"Alternatif": V.index, "Nilai Preferensi": V.values, "Peringkat": rank.values}) \
        .sort_values("Peringkat").reset_index(drop=True)

def guard():
    e = validate(st.session_state.data)
    if e:
        st.markdown('<div class="bad">Data alternatif tidak valid: ' + " ".join(e) + "</div>", unsafe_allow_html=True)
        return False
    return True

def all_w_ok():
    return all(weight_ok(weights(s)) for s in SCEN)

# ================================================================ Sidebar
with st.sidebar:
    st.markdown('<div class="side-logo">🏫</div><div class="side-title">SPK Fasilitas Kampus</div>'
                '<div class="side-sub">Sistem Pendukung Keputusan</div><hr class="side-hr">'
                '<div class="side-menu">MENU NAVIGASI</div>', unsafe_allow_html=True)
    st.radio("Menu", MENUS, key="menu", label_visibility="collapsed")

menu = st.session_state.menu
df = st.session_state.data

# ================================================================ Dashboard
if menu == "Dashboard":
    st.markdown("""<div class="hero"><div class="eyebrow">Sistem Pendukung Keputusan · Metode SAW</div>
    <h1>Penentuan Prioritas Perbaikan<br>Fasilitas Kampus</h1>
    <p>Membantu pengelola kampus membandingkan fasilitas yang perlu diperbaiki berdasarkan frekuensi penggunaan,
    gangguan fungsi, dan biaya perbaikan.</p></div>""", unsafe_allow_html=True)
    nb = int((CRIT_INFO["Jenis"] == "Benefit").sum()); nc = len(CRIT) - nb
    c1, c2, c3 = st.columns(3)
    with c1: kpi("Jumlah alternatif", len(df), "Fasilitas " + ", ".join(df["Alternatif"].astype(str)))
    with c2: kpi("Jumlah kriteria", 3, f"{nb} Benefit · {nc} Cost")
    with c3: kpi("Metode keputusan", "SAW", "Simple Additive Weighting")

    st.markdown('<div class="section">Prioritas sementara</div>', unsafe_allow_html=True)
    if guard() and all_w_ok():
        s = st.radio("Skenario", SCEN, horizontal=True, label_visibility="collapsed", key="dash_s")
        res = result_df(df, s)
        medals = {1: "🥇", 2: "🥈", 3: "🥉"}
        rows = "".join(
            f'<div class="rank-row"><div class="medal">{medals.get(int(r.Peringkat), "🏅")}</div>'
            f'<div class="nm">{r.Alternatif}</div><div class="bar"><div style="width:{min(r.Skor,1)*100:.1f}%"></div></div>'
            f'<div class="sc">{r.Skor:.4f}</div></div>' for r in res.rename(columns={"Nilai Preferensi": "Skor"}).itertuples())
        st.markdown(f'<div class="card">{rows}</div>', unsafe_allow_html=True)
    else:
        st.warning("Periksa data alternatif dan total bobot (harus 1,00) untuk melihat prioritas.")

    st.markdown('<div class="section">Alur penggunaan sistem</div>', unsafe_allow_html=True)
    flow = [("📝", "1. Input Data", "Masukkan nilai setiap fasilitas dan periksa validitas data.", "Data Alternatif"),
            ("⚙️", "2. Proses SAW", "Normalisasi nilai dan hitung nilai preferensi berdasarkan bobot.", "Perhitungan SAW"),
            ("🏆", "3. Hasil Keputusan", "Tampilkan skor akhir dan urutan prioritas perbaikan.", "Hasil dan Perangkingan"),
            ("🧪", "4. Pengujian", "Bandingkan perhitungan, ubah bobot, dan uji validasi input.", "Pengujian")]
    for k in (0, 2):
        a, ar, b = st.columns([10, 1.2, 10])
        for col, (ic, t, d, m) in zip((a, b), flow[k:k + 2]):
            with col:
                st.markdown(f'<div class="card flow"><div class="ic">{ic}</div><b>{t}</b><span>{d}</span></div>',
                            unsafe_allow_html=True)
                st.button(f"Buka {m} →", key=f"go_{m}", on_click=go, args=(m,), use_container_width=True)
        ar.markdown('<div class="arrow">➜</div>', unsafe_allow_html=True)

# ================================================================ Data Alternatif
elif menu == "Data Alternatif":
    head("Data Alternatif", "Ubah nilai langsung di tabel. Tambah alternatif lewat baris paling bawah; "
                            "hapus dengan memilih baris lalu tekan Delete.")
    st.markdown('<div class="card"><b>Satuan:</b> C1 = orang/hari · C2 = skala 1–5 (bilangan bulat) · '
                'C3 = juta rupiah</div>', unsafe_allow_html=True)
    edited = st.data_editor(
        df, num_rows="dynamic", use_container_width=True, key=f"editor_{st.session_state.ed_ver}", hide_index=True,
        column_config={
            "Alternatif": st.column_config.TextColumn("Alternatif", required=True),
            "C1": st.column_config.NumberColumn(COLS["C1"], min_value=0.0, format="%g"),
            "C2": st.column_config.NumberColumn(COLS["C2"], format="%g"),
            "C3": st.column_config.NumberColumn(COLS["C3"], min_value=0.0, format="%g")})
    live = validate(edited.reset_index(drop=True))
    if live:
        st.markdown('<div class="bad"><b>Perlu diperbaiki sebelum disimpan:</b><br>' + "<br>".join(f"• {e}" for e in live)
                    + "</div>", unsafe_allow_html=True)
    else:
        st.markdown('<div class="ok">✅ Semua input valid dan siap disimpan.</div>', unsafe_allow_html=True)
    b1, b2, _ = st.columns([1.3, 1.5, 5])
    if b1.button("💾 Simpan Data", use_container_width=True):
        if live:
            st.error("Data tidak disimpan. Perbaiki input terlebih dahulu.")
        else:
            d = edited.reset_index(drop=True)[["Alternatif", "C1", "C2", "C3"]].copy()
            d["Alternatif"] = d["Alternatif"].astype(str).str.strip()
            st.session_state.data = d
            st.toast("Data berhasil disimpan!", icon="✅")
            st.success("Data berhasil disimpan dan dipakai pada seluruh perhitungan.")
    b2.button("↩️ Reset Data Awal", on_click=reset_data, use_container_width=True)

# ================================================================ Kriteria dan Bobot
elif menu == "Kriteria dan Bobot":
    head("Kriteria dan Bobot", "Geser slider untuk mengubah bobot. Total bobot tiap skenario harus sama dengan 1,00.")
    table(CRIT_INFO)
    st.markdown('<div class="card"><b>Benefit</b>: semakin besar nilai, semakin diutamakan. &nbsp;·&nbsp; '
                '<b>Cost</b>: semakin kecil nilai, semakin diutamakan.</div>', unsafe_allow_html=True)
    cols = st.columns(2)
    for col, s in zip(cols, SCEN):
        with col:
            st.markdown(f'<div class="section" style="margin-top:.4rem">{"⚖️" if s == SCEN[0] else "💰"} {s}</div>',
                        unsafe_allow_html=True)
            for c in CRIT:
                st.slider(f"{c} · {NAMA[c]} ({TYPE[c]})", 0.0, 1.0, step=0.05, format="%.2f", key=f"w_{s}_{c}")
            tot = float(weights(s).sum())
            st.progress(min(max(tot, 0.0), 1.0))
            if abs(round(tot, 6) - 1) < 1e-6:
                st.markdown(f'<div class="ok">Total bobot = <b>{tot:.2f}</b> ✅ valid</div>', unsafe_allow_html=True)
            else:
                st.warning(f"Total bobot = {tot:.2f}. Harus 1,00 — perhitungan skenario ini tidak dijalankan.")
            st.button("↩️ Kembalikan bobot tugas", key=f"rst_{s}", on_click=reset_w, args=(s,))
    st.info("Bobot alternatif digunakan untuk menguji pengaruh kenaikan kepentingan biaya perbaikan.")

# ================================================================ Perhitungan SAW
elif menu == "Perhitungan SAW":
    head("Perhitungan SAW", "Pilih skenario bobot, angka akan terisi otomatis.")
    s = st.radio("Skenario bobot", SCEN, horizontal=True)
    if guard():
        w = weights(s)
        st.markdown('<span class="step">Bobot yang digunakan</span>', unsafe_allow_html=True)
        table(pd.DataFrame([w.values], columns=CRIT), "{:.2f}".format)
        if not weight_ok(w):
            st.warning(f"Total bobot {w.sum():.2f} ≠ 1. Perbaiki di menu Kriteria dan Bobot.")
        else:
            X, R, WR, V, rank = saw(df, w)
            st.markdown('<span class="step">A · Matriks Keputusan (X)</span>', unsafe_allow_html=True)
            table(X.reset_index(), "{:g}".format)
            st.markdown('<span class="step">B · Matriks Normalisasi (R)</span>', unsafe_allow_html=True)
            st.caption("Benefit: Rij = Xij / Max(Xij)   ·   Cost: Rij = Min(Xij) / Xij")
            table(R.reset_index(), "{:.4f}".format)
            st.markdown('<span class="step">C · Proses Nilai Preferensi</span>', unsafe_allow_html=True)
            st.caption("Vi = Σ (Rij × Wj)")
            rows = [{"Alternatif": a, "Perhitungan": " + ".join(f"({R.loc[a, c]:.4f} × {w[c]:.2f})" for c in CRIT),
                     "Vi": V[a]} for a in R.index]
            table(pd.DataFrame(rows), {"Vi": "{:.4f}".format})
            st.markdown('<span class="step">D · Hasil Akhir</span>', unsafe_allow_html=True)
            res = pd.DataFrame({"Alternatif": V.index, "Nilai Preferensi": V.values, "Peringkat": rank.values}) \
                .sort_values("Peringkat")
            table(res, {"Nilai Preferensi": "{:.4f}".format}, hl_first=True)
            b = res.iloc[0]
            st.markdown(f'<div class="ok">🥇 Prioritas pertama: <b>{b["Alternatif"]}</b> '
                        f'dengan nilai preferensi <b>{b["Nilai Preferensi"]:.4f}</b></div>', unsafe_allow_html=True)

# ================================================================ Hasil
elif menu == "Hasil dan Perangkingan":
    head("Hasil dan Perangkingan", "Perbandingan hasil kedua skenario bobot.")
    if guard():
        if not all_w_ok():
            st.warning("Total bobot salah satu skenario tidak sama dengan 1. Perbaiki di menu Kriteria dan Bobot.")
        else:
            t1, t2 = st.tabs(["⚖️ Hasil Bobot Awal", "💰 Hasil Bobot Alternatif"])
            for t, s in zip([t1, t2], SCEN):
                with t:
                    table(result_df(df, s), {"Nilai Preferensi": "{:.4f}".format}, hl_first=True)
            r1 = result_df(df, SCEN[0]).set_index("Alternatif")
            r2 = result_df(df, SCEN[1]).set_index("Alternatif")
            cmp_ = pd.DataFrame({
                "Skor Bobot Awal": r1["Nilai Preferensi"], "Peringkat Bobot Awal": r1["Peringkat"],
                "Skor Bobot Alternatif": r2["Nilai Preferensi"], "Peringkat Bobot Alternatif": r2["Peringkat"]})
            cmp_["Selisih Skor"] = cmp_["Skor Bobot Alternatif"] - cmp_["Skor Bobot Awal"]
            cmp_["Perubahan Peringkat"] = cmp_.apply(
                lambda r: "Tetap" if r["Peringkat Bobot Awal"] == r["Peringkat Bobot Alternatif"]
                else f'{int(r["Peringkat Bobot Awal"])} → {int(r["Peringkat Bobot Alternatif"])}', axis=1)
            cmp_ = cmp_.reset_index()
            st.markdown('<div class="section">Tabel perbandingan</div>', unsafe_allow_html=True)
            table(cmp_, {"Skor Bobot Awal": "{:.4f}".format, "Skor Bobot Alternatif": "{:.4f}".format,
                         "Selisih Skor": "{:+.4f}".format})
            long = pd.concat([r1.reset_index().assign(Skenario="Bobot Awal"),
                              r2.reset_index().assign(Skenario="Bobot Alternatif")])
            ch = alt.Chart(long).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6).encode(
                x=alt.X("Alternatif:N", title=None, axis=alt.Axis(labelAngle=0)),
                xOffset="Skenario:N", y=alt.Y("Nilai Preferensi:Q", title="Nilai preferensi", scale=alt.Scale(domain=[0, 1])),
                color=alt.Color("Skenario:N", scale=alt.Scale(range=["#7FA8F5", "#1E3A8A"]),
                                legend=alt.Legend(orient="top", title=None)),
                tooltip=["Alternatif", "Skenario", alt.Tooltip("Nilai Preferensi:Q", format=".4f"), "Peringkat"]
            ).properties(height=300).configure(background="#FFFFFF").configure_axis(
                labelColor="#0F2A5C", titleColor="#0F2A5C", gridColor="#E3EDFF").configure_legend(labelColor="#0F2A5C")
            st.markdown('<div class="section">Grafik skor</div>', unsafe_allow_html=True)
            st.altair_chart(ch, use_container_width=True, theme=None)
            ix = cmp_.set_index("Alternatif")["Selisih Skor"]
            naik, turun = ix.idxmax(), ix.idxmin()
            berubah = (cmp_["Perubahan Peringkat"] != "Tetap").any()
            st.markdown(f"""<div class="card"><h4>💡 Penjelasan singkat</h4>
            Setelah bobot biaya dinaikkan, skor <b>{naik}</b> berubah paling positif ({ix[naik]:+.4f}), sedangkan
            <b>{turun}</b> paling negatif ({ix[turun]:+.4f}). Peringkat
            {"mengalami perubahan pada beberapa alternatif." if berubah else "tidak berubah pada data ini."}</div>""",
                        unsafe_allow_html=True)

# ================================================================ Pengujian
elif menu == "Pengujian":
    head("Pengujian", "Tiga pengujian sesuai instruksi tugas.")
    tA, tB, tC = st.tabs(["A · Uji Hasil Perhitungan", "B · Uji Perubahan Bobot", "C · Uji Validasi Data"])
    data_ok = not validate(df)
    w_ok = all_w_ok()
    if data_ok and w_ok:
        r1 = result_df(df, SCEN[0]).set_index("Alternatif")
        r2 = result_df(df, SCEN[1]).set_index("Alternatif").loc[r1.index]
        proto = pd.DataFrame({"Alternatif": r1.index, "Skor Bobot Awal": r1["Nilai Preferensi"].values,
                              "Peringkat Bobot Awal": r1["Peringkat"].values,
                              "Skor Bobot Alternatif": r2["Nilai Preferensi"].values,
                              "Peringkat Bobot Alternatif": r2["Peringkat"].values})
    fm = {"Skor Bobot Awal": "{:.4f}".format, "Skor Bobot Alternatif": "{:.4f}".format}

    with tA:
        st.markdown('<span class="step">Hasil manual (acuan data simulasi awal)</span>', unsafe_allow_html=True)
        table(MANUAL, fm)
        if data_ok and w_ok:
            st.markdown('<span class="step">Hasil prototipe</span>', unsafe_allow_html=True)
            table(proto, fm)
            d = df.copy(); d["Alternatif"] = d["Alternatif"].astype(str).str.strip()
            d = d.sort_values("Alternatif").reset_index(drop=True)
            same_data = (list(d["Alternatif"]) == ["A", "B", "C"]
                         and d[CRIT].astype(float).equals(INIT[CRIT].astype(float)))
            same_w = all(np.allclose(weights(s).values, DEFAULT_W[s]) for s in SCEN)
            if same_data and same_w:
                p = proto.set_index("Alternatif").loc[["A", "B", "C"]]
                m = MANUAL.set_index("Alternatif")
                if all((p[c].round(4) == m[c]).all() for c in m.columns):
                    st.success("✅ Hasil prototipe SESUAI dengan perhitungan manual (skor dan peringkat).")
                else:
                    st.error("❌ Hasil prototipe tidak sesuai dengan perhitungan manual.")
            else:
                st.info("Data atau bobot telah diubah. Angka manual di atas hanya acuan untuk data simulasi awal, "
                        "bukan pembanding untuk data yang sudah diubah.")
        else:
            st.warning("Data atau bobot tidak valid, hasil prototipe belum dapat ditampilkan.")

    with tB:
        st.markdown('<div class="card">Bobot biaya dinaikkan dari <b>0,20</b> (awal) menjadi <b>0,50</b> (alternatif) '
                    'dengan alternatif dan nilai data yang sama.</div>', unsafe_allow_html=True)
        if data_ok and w_ok:
            table(proto, fm)
        else:
            st.warning("Data atau bobot tidak valid.")
        st.markdown("""<div class="card"><h4>📖 Interpretasi</h4>
        Kenaikan bobot biaya dapat meningkatkan keuntungan skor bagi alternatif dengan biaya perbaikan lebih rendah,
        karena pada kriteria Cost nilai normalisasi terbesar dimiliki biaya terkecil. Peringkat dapat berubah atau
        tetap sama, bergantung pada data dan bobot yang digunakan.</div>
        <div class="card"><h4>✔️ Yang masih harus diverifikasi pengelola</h4>
        • Frekuensi penggunaan fasilitas sebenarnya.<br>• Tingkat gangguan fungsi berdasarkan pemeriksaan.<br>
        • Estimasi biaya perbaikan.<br>• Ketersediaan anggaran.</div>""", unsafe_allow_html=True)

    with tC:
        st.markdown('<div class="card">Masukkan skor gangguan fungsi untuk diuji (contoh: <b>6</b>).</div>',
                    unsafe_allow_html=True)
        val = st.text_input("Skor gangguan fungsi", value="6")
        if st.button("🔍 Uji Validasi"):
            try:
                x = float(val.replace(",", "."))
                valid = x == int(x) and 1 <= x <= 5
            except (ValueError, OverflowError):
                valid = False
            if valid:
                st.success(f"Input valid: skor {int(x)} berada pada rentang 1–5.")
            else:
                st.error("Skor gangguan tidak valid. Masukkan skor pada rentang 1–5.")
