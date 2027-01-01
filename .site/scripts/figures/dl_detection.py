import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure, v

F = "Deep Learning/Convolutional Neural Networks/Object Detection and Segmentation"

f = Figure("outputs", 460, 170)
def bear(x, y, fill, stroke="muted"):
    f.parts.append(f'<path d="M{x} {y+22}q4 -16 18 -14l6 -8 6 4 2 8q6 4 2 10l-2 16h-6l-2 -10h-10l-2 10h-6z" style="fill:{v(fill)};stroke:{v(stroke)};stroke-width:1.5"/>')
for i, (a, b) in enumerate((("classify", "“bear”"), ("detect", "two boxes"), ("semantic", "bear pixels"), ("instance", "bear 1, bear 2"))):
    x = 6 + i * 114
    f.rect(x, 30, 106, 82, "plain", 6)
    fills = (("oat", "oat"), ("oat", "oat"), ("orange", "orange"), ("orange", "link"))[i]
    bear(x + 16, 46, fills[0]); bear(x + 48, 52, fills[1])
    if i == 1:
        for bx, by in ((x + 12, 40), (x + 46, 46)):
            f.parts.append(f'<rect x="{bx}" y="{by}" width="44" height="52" style="fill:none;stroke:{v("orange")};stroke-width:2"/>')
    f.text(x + 53, 20, a, 13, bold=True); f.text(x + 53, 132, b, 12, "muted")
f.save(F)

f = Figure("unet", 460, 230)
sizes = [(20, 10, 60, 52), (52, 84, 46, 40), (92, 146, 34, 30)]
for i, (x, y, w, h) in enumerate(sizes):
    f.rect(x, y, w, h, "plain", 5); f.rect(460 - x - w, y, w, h, "soft" if i else "accent", 5)
    f.arrow(x + w + 4, y + h / 2, 460 - x - w - 6, y + h / 2)
    if i < 2:
        f.arrow(x + w / 2 + 4, y + h + 2, sizes[i + 1][0] + 18, sizes[i + 1][1] - 2)
        nx = 460 - sizes[i + 1][0] - 18
        f.arrow(nx, sizes[i + 1][1] - 2, 460 - x - w / 2 - 4, y + h + 2)
f.box(188, 190, 84, 32, "what is it?", size=12)
f.arrow(118, 178, 186, 204); f.arrow(274, 204, 342, 178)
f.text(230, 28, "fine detail", 12, "muted"); f.text(230, 96, "detail", 12, "muted"); f.text(230, 153, "coarse", 12, "muted")
f.save(F)
