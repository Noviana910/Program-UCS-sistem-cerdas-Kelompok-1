"""Membuat dataset graf Travel Planner (16 destinasi + 8 hotel) -> data/locations.csv & data/edges.csv.
Bobot edge = jarak jalan (km) = jarak garis lurus x faktor 1.1-1.4 (dibulatkan ke atas 0.1 km),
sehingga bobot SELALU >= jarak garis lurus (heuristik A* bersifat admissible)."""
import csv, math, itertools

LOC = [  # id, nama, tipe, x(km), y(km), harga/malam
 ("D01","Taman Laut Koral","destinasi",3,15,0),("D02","Kampung Batik","destinasi",9,12,0),
 ("D03","Observatorium Bintang","destinasi",19,16,0),("D04","Pasar Seni Pelangi","destinasi",6,9,0),
 ("D05","Museum Maritim","destinasi",2,10,0),("D06","Kebun Raya Lestari","destinasi",14,14,0),
 ("D07","Pantai Pasir Emas","destinasi",1,5,0),("D08","Air Terjun Bidadari","destinasi",17,10,0),
 ("D09","Candi Sari Wangi","destinasi",11,8,0),("D10","Benteng Lawas","destinasi",8,3,0),
 ("D11","Danau Cermin","destinasi",15,5,0),("D12","Kota Tua","destinasi",10,15,0),
 ("D13","Taman Satwa Nusantara","destinasi",20,6,0),("D14","Galeri Seni Modern","destinasi",5,13,0),
 ("D15","Sentra Kuliner Malam","destinasi",12,11,0),("D16","Bukit Pelangi","destinasi",19,2,0),
 ("H1","Hotel Melati Asri","hotel",4,7,350000),("H2","Grand Samudra","hotel",2,13,850000),
 ("H3","Batik Inn","hotel",8,10,450000),("H4","Bintang Resort","hotel",18,13,1200000),
 ("H5","Hotel Cendana","hotel",12,6,550000),("H6","Villa Danau","hotel",16,7,750000),
 ("H7","Losmen Pelangi","hotel",9,5,300000),("H8","Pusat Kota Suites","hotel",11,13,600000),
]
K = 3
def d(a, b): return math.hypot(a[3]-b[3], a[4]-b[4])
pairs = set()
for a in LOC:
    near = sorted((b for b in LOC if b is not a), key=lambda b: d(a, b))[:K]
    for b in near: pairs.add(tuple(sorted((a[0], b[0]))))
by = {l[0]: l for l in LOC}
# pastikan graf terhubung (gabungkan komponen dengan edge terpendek antar komponen)
def comps():
    adj = {l[0]: set() for l in LOC}
    for u, v in pairs: adj[u].add(v); adj[v].add(u)
    seen, out = set(), []
    for n in adj:
        if n in seen: continue
        st, c = [n], set()
        while st:
            x = st.pop()
            if x in c: continue
            c.add(x); st.extend(adj[x]-c)
        seen |= c; out.append(c)
    return out
while len(cs := comps()) > 1:
    a, b = min(((x, y) for x in cs[0] for y in cs[1]), key=lambda p: d(by[p[0]], by[p[1]]))
    pairs.add(tuple(sorted((a, b))))
with open("data/locations.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id","nama","tipe","x_km","y_km","harga_per_malam"]); w.writerows(LOC)
with open("data/edges.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["asal","tujuan","jarak_km"])
    for i, (u, v) in enumerate(sorted(pairs)):
        factor = 1.1 + 0.1 * ((i * 7) % 4)            # 1.1 .. 1.4 (deterministik)
        w.writerow([u, v, math.ceil(d(by[u], by[v]) * factor * 10) / 10])
print(len(LOC), "node,", len(pairs), "edge")
