"""CLI Travel Planner.  Contoh:
python main.py --dest "Taman Laut Koral" "Kampung Batik" "Observatorium Bintang" --budget 600000"""
import argparse
from planner import *

def main():
    ap = argparse.ArgumentParser(description="Travel Planner berbasis Uniform Cost Search")
    ap.add_argument("--dest", nargs="+", help="nama/ID destinasi")
    ap.add_argument("--budget", type=int, default=600000, help="budget hotel per malam (Rp)")
    ap.add_argument("--list", action="store_true", help="tampilkan daftar lokasi")
    a = ap.parse_args(); g = Graph()
    if a.list or not a.dest:
        for i, n in g.nodes.items(): print(i, n["nama"], n["tipe"], rupiah(n["harga"]) if n["harga"] else "")
        return
    ids = [g.id_of(x) for x in a.dest]
    print(f"Destinasi: {', '.join(g.name(i) for i in ids)} | Budget: {rupiah(a.budget)}/malam\n")
    for r in recommend(g, ids, a.budget):
        tag = f"#{r['rank']}" if r["rank"] else "DI LUAR BUDGET"
        print(f"[{tag}] {r['nama']} ({rupiah(r['harga'])}) total {r['total_km']} km")
        for d, leg in r["legs"].items(): print(f"     → {g.name(d)}: {leg.cost:.1f} km  ({fmt_path(g, leg.path)})")
    best = next((r for r in recommend(g, ids, a.budget) if r["rank"] == 1), None)
    if best:
        it = itinerary(g, best["hotel"], ids)
        print(f"\nRute wisata dari {best['nama']}: {fmt_path(g, it['route'])}\nTotal {it['total_km']} km (pulang-pergi)")
    else: print("\nTidak ada hotel yang sesuai budget.")
if __name__ == "__main__": main()
