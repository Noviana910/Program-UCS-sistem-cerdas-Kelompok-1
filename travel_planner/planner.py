"""Inti sistem: graf lokasi, UCS (utama), GBFS & A* (pembanding), rekomendasi hotel & itinerari."""
import csv, heapq, math, os
from dataclasses import dataclass

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

@dataclass
class Result:
    path: list          # daftar id node dari awal ke tujuan ([] jika tidak ada)
    cost: float         # total jarak (km)
    expanded: list      # urutan node yang di-expand
    algo: str = ""

class Graph:
    def __init__(self, data_dir=DATA):
        self.nodes, self.adj = {}, {}
        with open(os.path.join(data_dir, "locations.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                self.nodes[r["id"]] = dict(nama=r["nama"], tipe=r["tipe"], x=float(r["x_km"]),
                                           y=float(r["y_km"]), harga=int(r["harga_per_malam"]))
                self.adj[r["id"]] = []
        with open(os.path.join(data_dir, "edges.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                w = float(r["jarak_km"])
                if w < 0: raise ValueError("Bobot edge tidak boleh negatif (syarat UCS)")
                self.adj[r["asal"]].append((r["tujuan"], w)); self.adj[r["tujuan"]].append((r["asal"], w))
    def hotels(self): return [i for i, n in self.nodes.items() if n["tipe"] == "hotel"]
    def destinations(self): return [i for i, n in self.nodes.items() if n["tipe"] == "destinasi"]
    def name(self, i): return self.nodes[i]["nama"]
    def id_of(self, nama):
        for i, n in self.nodes.items():
            if n["nama"].lower() == nama.lower() or i == nama: return i
        raise KeyError(nama)
    def straight(self, a, b):  # heuristik h(n): jarak garis lurus (admissible)
        A, B = self.nodes[a], self.nodes[b]
        return math.hypot(A["x"]-B["x"], A["y"]-B["y"])

def _path(parent, goal):
    p = [goal]
    while parent[p[-1]] is not None: p.append(parent[p[-1]])
    return p[::-1]

def ucs(g, start, goal):
    """Uniform Cost Search: f(n) = g(n). Sesuai pseudocode pada presentasi."""
    pq, dist, parent, visited, expanded = [(0.0, start)], {start: 0.0}, {start: None}, set(), []
    while pq:
        cost, node = heapq.heappop(pq)
        if node in visited: continue
        visited.add(node); expanded.append(node)
        if node == goal: return Result(_path(parent, goal), cost, expanded, "UCS")
        for nb, w in g.adj[node]:
            nc = cost + w
            if nc < dist.get(nb, math.inf):
                dist[nb], parent[nb] = nc, node
                heapq.heappush(pq, (nc, nb))
    return Result([], math.inf, expanded, "UCS")

def _informed(g, start, goal, use_g, algo):
    pq, best, parent, visited, expanded = [(g.straight(start, goal), 0.0, start)], {start: 0.0}, {start: None}, set(), []
    while pq:
        _, cost, node = heapq.heappop(pq)
        if node in visited: continue
        visited.add(node); expanded.append(node)
        if node == goal: return Result(_path(parent, goal), cost, expanded, algo)
        for nb, w in g.adj[node]:
            nc = cost + w
            if nb in visited: continue
            if use_g and nc >= best.get(nb, math.inf): continue
            if not use_g and nb in parent: continue
            best[nb], parent[nb] = nc, node
            f = (nc if use_g else 0.0) + g.straight(nb, goal)
            heapq.heappush(pq, (f, nc, nb))
    return Result([], math.inf, expanded, algo)

def astar(g, s, t): return _informed(g, s, t, True, "A*")    # f = g + h
def gbfs(g, s, t):  return _informed(g, s, t, False, "GBFS")  # f = h

ALGOS = {"UCS": ucs, "A*": astar, "GBFS": gbfs}

def recommend(g, dest_ids, budget):
    """Jalankan UCS hotel->tiap destinasi, jumlahkan jarak, beri status budget, lalu ranking."""
    rows = []
    for h in g.hotels():
        legs = {d: ucs(g, h, d) for d in dest_ids}
        harga = g.nodes[h]["harga"]
        rows.append(dict(hotel=h, nama=g.name(h), harga=harga, legs=legs,
                         total_km=round(sum(r.cost for r in legs.values()), 1),
                         dalam_budget=harga <= budget))
    rows.sort(key=lambda r: (not r["dalam_budget"], r["total_km"]))
    rank = 0
    for r in rows:
        if r["dalam_budget"]: rank += 1; r["rank"] = rank
        else: r["rank"] = None
    return rows

def itinerary(g, hotel, dest_ids, return_to_hotel=True):
    """Urutan kunjungan greedy (tujuan terdekat berdasarkan jarak UCS); tiap ruas memakai jalur UCS."""
    cur, todo, route, total = hotel, list(dest_ids), [hotel], 0.0
    legs = []
    while todo:
        r = min((ucs(g, cur, d) for d in todo), key=lambda r: r.cost)
        legs.append(r); total += r.cost; route += r.path[1:]; cur = r.path[-1]; todo.remove(cur)
    if return_to_hotel:
        r = ucs(g, cur, hotel); legs.append(r); total += r.cost; route += r.path[1:]
    return dict(route=route, total_km=round(total, 1), legs=legs)

def fmt_path(g, path): return " → ".join(g.name(p) for p in path)
def rupiah(x): return "Rp" + f"{x:,.0f}".replace(",", ".")
