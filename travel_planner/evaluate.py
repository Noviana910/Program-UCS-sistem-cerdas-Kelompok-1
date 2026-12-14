"""Menghasilkan bukti pengujian (results/*.md, *.png) untuk Bab IV laporan."""
import os, math
from planner import *
from viz import draw
import matplotlib.pyplot as plt
os.makedirs("results", exist_ok=True)
g = Graph(); out = []
P = out.append

# 1. Skenario pencarian (UCS)
SK = [("S1", "H1", "D01"), ("S2", "H8", "D03"), ("S3", "H7", "D13"), ("S4", "H3", "D16"), ("S5", "H6", "D07")]
P("## A. Skenario pencarian UCS\n\n| Skenario | Awal | Tujuan | Jalur UCS | Jarak (km) | Node di-expand |\n|---|---|---|---|---:|---:|")
for s, a, b in SK:
    r = ucs(g, a, b); P(f"| {s} | {g.name(a)} | {g.name(b)} | {fmt_path(g, r.path)} | {r.cost:.1f} | {len(r.expanded)} |")

# 2. Perbandingan UCS / A* / GBFS
P("\n## B. Perbandingan UCS vs A* vs GBFS (graf & skenario sama)\n\n| Skenario | UCS km | A* km | GBFS km | Expand UCS | Expand A* | Expand GBFS | GBFS optimal? |\n|---|---:|---:|---:|---:|---:|---:|:--:|")
for s, a, b in SK:
    u, A, G = ucs(g, a, b), astar(g, a, b), gbfs(g, a, b)
    P(f"| {s} | {u.cost:.1f} | {A.cost:.1f} | {G.cost:.1f} | {len(u.expanded)} | {len(A.expanded)} | {len(G.expanded)} | {'ya' if math.isclose(G.cost, u.cost) else 'TIDAK'} |")
tot = {k: [0, 0, 0, 0] for k in ALGOS}   # total cost, total expand, #optimal, n
for h in g.hotels():
    for d in g.destinations():
        base = ucs(g, h, d).cost
        for k, f in ALGOS.items():
            r = f(g, h, d); t = tot[k]; t[0] += r.cost; t[1] += len(r.expanded); t[2] += math.isclose(r.cost, base); t[3] += 1
P("\n**Agregat 128 pasangan hotel–destinasi (8 hotel × 16 destinasi):**\n\n| Algoritma | Rata-rata jarak (km) | Rata-rata node di-expand | Jumlah jalur optimal |\n|---|---:|---:|---:|")
for k, t in tot.items(): P(f"| {k} | {t[0]/t[3]:.2f} | {t[1]/t[3]:.1f} | {t[2]}/{t[3]} |")

# 3. Rekomendasi hotel
DEST = ["D01", "D02", "D03"]
for nm, bud in [("Budget Rp600.000", 600000), ("Budget Rp400.000", 400000), ("Budget Rp250.000", 250000)]:
    P(f"\n## C. Rekomendasi hotel – {nm} (destinasi: {', '.join(g.name(d) for d in DEST)})\n\n| Hotel | Harga/malam | Total jarak (km) | Status | Ranking |\n|---|---:|---:|---|:--:|")
    for r in recommend(g, DEST, bud):
        P(f"| {r['nama']} | {rupiah(r['harga'])} | {r['total_km']} | {'Dalam budget' if r['dalam_budget'] else 'Di luar budget'} | {r['rank'] or '-'} |")
    if not any(r["dalam_budget"] for r in recommend(g, DEST, bud)): P("\n*Tidak ada hotel yang sesuai budget.*")

it = itinerary(g, "H8", DEST)
P(f"\n## D. Itinerari dari Pusat Kota Suites\n\nUrutan: {fmt_path(g, it['route'])}\n\nTotal: {it['total_km']} km (pulang-pergi)")
open("results/hasil_pengujian.md", "w", encoding="utf-8").write("\n".join(out)); print("\n".join(out))

draw(g, title="Graf Travel Planner (persegi = hotel, lingkaran = destinasi; bobot = km)").savefig("results/graf_lengkap.png", dpi=150, bbox_inches="tight")
r = ucs(g, "H8", "D03")
draw(g, r.path, f"Rute UCS: {fmt_path(g, r.path)} ({r.cost:.1f} km)").savefig("results/rute_ucs_S2.png", dpi=150, bbox_inches="tight")
