import math, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from planner import *

def bellman_ford(g, s):  # pembanding independen
    d = {n: math.inf for n in g.nodes}; d[s] = 0
    for _ in range(len(g.nodes)):
        for u in g.adj:
            for v, w in g.adj[u]:
                if d[u] + w < d[v]: d[v] = d[u] + w
    return d

class T(unittest.TestCase):
    g = Graph()
    def test_jumlah_node(self):
        self.assertEqual(len(self.g.destinations()), 16); self.assertEqual(len(self.g.hotels()), 8)
    def test_ucs_optimal_semua_pasangan(self):  # 8 hotel x 16 destinasi = 128 kasus
        for h in self.g.hotels():
            ref = bellman_ford(self.g, h)
            for d in self.g.destinations():
                self.assertAlmostEqual(ucs(self.g, h, d).cost, ref[d], places=6)
    def test_astar_optimal(self):
        for h in self.g.hotels():
            for d in self.g.destinations():
                self.assertAlmostEqual(astar(self.g, h, d).cost, ucs(self.g, h, d).cost, places=6)
    def test_jalur_valid(self):
        r = ucs(self.g, "H1", "D03"); self.assertEqual((r.path[0], r.path[-1]), ("H1", "D03"))
        tot = sum(dict(self.g.adj[a])[b] for a, b in zip(r.path, r.path[1:]))
        self.assertAlmostEqual(tot, r.cost, places=6)
    def test_heuristik_admissible(self):
        for u in self.g.adj:
            for v, w in self.g.adj[u]: self.assertLessEqual(self.g.straight(u, v), w + 1e-9)
    def test_filter_budget(self):
        rows = recommend(self.g, ["D01", "D02", "D03"], 600000)
        for r in rows: self.assertEqual(r["dalam_budget"], r["harga"] <= 600000)
        self.assertTrue(all(r["rank"] is None for r in rows if not r["dalam_budget"]))
        self.assertEqual([r["rank"] for r in rows if r["rank"]], list(range(1, 6)))
    def test_budget_terlalu_kecil(self):
        self.assertFalse(any(r["rank"] for r in recommend(self.g, ["D01"], 100000)))
    def test_node_sama(self):
        r = ucs(self.g, "H1", "H1"); self.assertEqual((r.cost, r.path), (0.0, ["H1"]))
    def test_tidak_terhubung(self):
        d = tempfile.mkdtemp()
        open(d + "/locations.csv", "w").write("id,nama,tipe,x_km,y_km,harga_per_malam\nA,A,hotel,0,0,1\nB,B,destinasi,1,1,0\n")
        open(d + "/edges.csv", "w").write("asal,tujuan,jarak_km\n")
        r = ucs(Graph(d), "A", "B"); self.assertEqual(r.path, []); self.assertTrue(math.isinf(r.cost))
    def test_bobot_negatif_ditolak(self):
        d = tempfile.mkdtemp()
        open(d + "/locations.csv", "w").write("id,nama,tipe,x_km,y_km,harga_per_malam\nA,A,hotel,0,0,1\nB,B,destinasi,1,1,0\n")
        open(d + "/edges.csv", "w").write("asal,tujuan,jarak_km\nA,B,-1\n")
        with self.assertRaises(ValueError): Graph(d)
    def test_itinerary_mengunjungi_semua(self):
        it = itinerary(self.g, "H8", ["D01", "D02", "D03"])
        for d in ["D01", "D02", "D03"]: self.assertIn(d, it["route"])
        self.assertEqual(it["route"][0], it["route"][-1])
if __name__ == "__main__": unittest.main(verbosity=2)
