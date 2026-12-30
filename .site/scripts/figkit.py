"""Small helper for the lesson diagrams: theme-aware SVG written into the vault.

Colours are CSS variables with light fallbacks, so an inlined figure follows the site theme and the file
still reads in Obsidian. A figure script is in figures/; run it from anywhere to rewrite its SVGs.
Text that would not fit its box raises an error instead of shipping a clipped diagram.
"""
import pathlib
from xml.sax.saxutils import escape

VAULT = pathlib.Path(__file__).resolve().parents[2]
C = {"card": "#fffdf8", "oat": "#f4ecdd", "crust": "#e5d9c5", "ink": "#2e1b10", "muted": "#7a5c45", "orange": "#e8690f", "link": "#b04a08"}
v = lambda name: f"var(--{name},{C[name]})"
STYLES = {"plain": ("card", "crust"), "soft": ("oat", "crust"), "accent": ("card", "orange"), "fill": ("orange", "orange")}


class Figure:
    def __init__(self, name, width, height):
        self.name, self.w, self.h, self.parts = name, width, height, []

    def text(self, x, y, s, size=14, color="ink", anchor="middle", bold=False):
        w = len(s) * size * 0.54
        left = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        if left < 0 or left + w > self.w:
            raise ValueError(f"{self.name}: text leaves the figure: {s!r}")
        weight = ";font-weight:600" if bold else ""
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="fill:{v(color)};font-size:{size}px{weight}">{escape(s)}</text>')

    def rect(self, x, y, w, h, style="plain", rx=10):
        fill, stroke = STYLES[style]
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" style="fill:{v(fill)};stroke:{v(stroke)};stroke-width:1.5"/>')

    def box(self, x, y, w, h, title, sub=(), style="plain", size=14):
        sub = [sub] if isinstance(sub, str) else list(sub)
        for s, px in [(title, size)] + [(s, 12) for s in sub]:
            if len(s) * px * 0.54 > w - 10:
                raise ValueError(f"{self.name}: text too wide for its box: {s!r}")
        self.rect(x, y, w, h, style)
        top = y + h / 2 - (size + 17 * len(sub)) / 2 + size - 2
        self.text(x + w / 2, round(top, 1), title, size, bold=True)
        for i, s in enumerate(sub):
            self.text(x + w / 2, round(top + 17 * (i + 1), 1), s, 12, "muted")

    def line(self, x1, y1, x2, y2, color="muted", width=1.5, arrow=False):
        head = f' marker-end="url(#{self.name}-head)"' if arrow else ""
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:{v(color)};stroke-width:{width}"{head}/>')

    def arrow(self, x1, y1, x2, y2):
        self.line(x1, y1, x2, y2, arrow=True)

    def dot(self, x, y, r=5, color="orange"):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{v(color)}"/>')

    def save(self, folder):
        head = (f'<defs><marker id="{self.name}-head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                f'<path d="M0 0L10 5L0 10z" style="fill:{v("muted")}"/></marker></defs>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{min(680, round(self.w * 1.35))}">\n'
               + head + "\n" + "\n".join(self.parts) + "\n</svg>\n")
        out = VAULT / folder / "_figures" / f"{self.name}.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(svg, encoding="utf8")
