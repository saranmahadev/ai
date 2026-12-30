"""Diagram for Approximate Nearest Neighbor Search with HNSW."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

pts = {"A": (0, 0), "B": (5, 0), "C": (3, 4), "D": (7, 5), "E": (10, 1), "query": (10, 0)}
at = {k: (40 + 36 * x, 196 - 32 * y) for k, (x, y) in pts.items()}
f = Figure("dead-end", 440, 240)
for a, b in ("AB", "AC", "CD", "DE"):
    f.line(*at[a], *at[b])
for k in "ABCDE":
    f.dot(*at[k], 7, "ink")
    f.text(at[k][0], at[k][1] - 14, k, 14)
x, y = at["query"]
f.dot(x, y + 8, 7, "orange")
f.text(x - 4, y + 32, "query", 13, "link")
f.text(at["B"][0], at["B"][1] + 28, "dead end", 13, "muted")
f.save("RAG/Vector Search and Indexing")
