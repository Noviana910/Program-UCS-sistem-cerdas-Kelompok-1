import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def draw(g, path=None, title="", ax=None):
    own = ax is None
    if own: fig, ax = plt.subplots(figsize=(10, 7.5))
    for u in g.adj:
        for v, w in g.adj[u]:
            if u < v:
                a, b = g.nodes[u], g.nodes[v]
                ax.plot([a["x"], b["x"]], [a["y"], b["y"]], color="#c8ccd2", lw=1, zorder=1)
                ax.text((a["x"]+b["x"])/2, (a["y"]+b["y"])/2, f"{w:g}", fontsize=6, color="#7a808a", ha="center", va="center",
                        bbox=dict(fc="white", ec="none", pad=0.4), zorder=2)
    if path:
        for u, v in zip(path, path[1:]):
            a, b = g.nodes[u], g.nodes[v]
            ax.plot([a["x"], b["x"]], [a["y"], b["y"]], color="#e4572e", lw=3, zorder=3)
    for i, n in g.nodes.items():
        hot = n["tipe"] == "hotel"; on = bool(path) and i in path
        ax.scatter(n["x"], n["y"], s=170 if hot else 110, marker="s" if hot else "o",
                   color="#1f6f8b" if hot else "#f2a541", edgecolor="#e4572e" if on else "white", linewidths=2, zorder=4)
        ax.text(n["x"], n["y"]+0.55, i, fontsize=7, ha="center", weight="bold", zorder=5)
    ax.set_title(title, fontsize=11); ax.set_aspect("equal"); ax.axis("off")
    if own: return fig
