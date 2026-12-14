"""Antarmuka web Travel Planner.  Jalankan: streamlit run app.py"""
import streamlit as st
from planner import *
from viz import draw

st.set_page_config(page_title="Travel Planner UCS", layout="wide")
g = Graph()


def md_table(rows):
    """Tabel markdown murni (tanpa pandas/pyarrow, aman di laptop dengan Application Control)."""
    cols = list(rows[0].keys())
    esc = lambda x: str(x).replace("|", "/").replace("*", "\\*")
    out = ["| " + " | ".join(esc(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    out += ["| " + " | ".join(esc(r[c]) for c in cols) + " |" for r in rows]
    st.markdown("\n".join(out))
st.title("🧭 Travel Planner – Uniform Cost Search")
st.caption("Kelompok 1 · Sistem Cerdas · Mencari rute berjarak minimum lalu menyaring hotel sesuai anggaran")

with st.sidebar:
    st.header("Input")
    dests = st.multiselect("Destinasi wisata", g.destinations(), format_func=g.name,
                           default=["D01", "D02", "D03"])
    budget = st.number_input("Budget hotel per malam (Rp)", 0, 5_000_000, 600_000, step=50_000)
    show_algo = st.checkbox("Bandingkan UCS vs A* vs GBFS", value=True)

if not dests:
    st.info("Pilih minimal satu destinasi."); st.stop()

rows = recommend(g, dests, budget)
st.subheader("Ranking hotel")
md_table([{"Ranking": str(r["rank"] or "-"), "Hotel": r["nama"], "Harga/malam": rupiah(r["harga"]),
               "Total jarak (km)": r["total_km"], "Status": "✅ Dalam budget" if r["dalam_budget"] else "❌ Di luar budget"}
              for r in rows])

best = next((r for r in rows if r["rank"] == 1), None)
if not best:
    st.warning("Tidak ada hotel yang sesuai budget. Naikkan anggaran."); st.stop()

c1, c2 = st.columns([1, 1.3])
with c1:
    st.subheader(f"Rekomendasi: {best['nama']}")
    st.write(f"{rupiah(best['harga'])}/malam · total jarak {best['total_km']} km")
    for d, leg in best["legs"].items():
        st.markdown(f"**{g.name(d)}** — {leg.cost:.1f} km  \n{fmt_path(g, leg.path)}")
    it = itinerary(g, best["hotel"], dests)
    st.markdown("**Rute wisata (pulang-pergi)**"); st.write(fmt_path(g, it["route"])); st.write(f"Total {it['total_km']} km")
with c2:
    pick = st.selectbox("Tampilkan rute pada peta ke:", dests, format_func=g.name)
    leg = best["legs"][pick]
    st.pyplot(draw(g, leg.path, f"UCS: {g.name(best['hotel'])} → {g.name(pick)} ({leg.cost:.1f} km)"))

if show_algo:
    st.subheader("Perbandingan algoritma (hotel rekomendasi → destinasi)")
    tbl = []
    for d in dests:
        row = {"Destinasi": g.name(d)}
        for k, f in ALGOS.items():
            r = f(g, best["hotel"], d); row[f"{k} (km)"] = round(r.cost, 1); row[f"{k} expand"] = len(r.expanded)
        tbl.append(row)
    md_table(tbl)
    with st.expander("Urutan node yang di-expand UCS"):
        for d in dests: st.write(g.name(d), ":", " → ".join(ucs(g, best["hotel"], d).expanded))