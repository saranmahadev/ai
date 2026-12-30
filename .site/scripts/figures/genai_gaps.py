import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("personalise", 460, 190)
f.text(12, 20, "Textual inversion", anchor="start", bold=True)
f.box(12, 30, 120, 48, "new word", style="accent"); f.arrow(134, 54, 168, 54)
f.box(170, 30, 130, 48, "model", "frozen"); f.arrow(302, 54, 336, 54)
f.box(338, 30, 110, 48, "image")
f.text(12, 112, "DreamBooth", anchor="start", bold=True)
f.box(12, 124, 120, 48, "your photos", "+ class images"); f.arrow(134, 148, 168, 148)
f.box(170, 124, 130, 48, "model", "weights change", "accent"); f.arrow(302, 148, 336, 148)
f.box(338, 124, 110, 48, "image")
f.save("Generative AI/Image Generation and Editing")

f = Figure("consistency", 460, 190)
pts = [(40, 40), (130, 34), (220, 44), (300, 70), (362, 112), (400, 156)]
for a, b in zip(pts, pts[1:]): f.line(*a, *b)
for x, y in pts[:-1]: f.dot(x, y, 4, "muted")
f.dot(*pts[-1], 7)
f.text(40, 20, "noise", bold=True); f.text(436, 162, "data", bold=True)
for x, y in (pts[0], pts[2]): f.line(x, y + 6, 392, 147, color="orange", width=2, arrow=True)
f.text(130, 130, "one jump", 13, "muted")
f.text(372, 62, "many steps", 13, "muted")
f.save("Generative AI/Image Generation and Editing")

f = Figure("voice", 460, 180)
for i, (a, b) in enumerate((("speech in", ""), ("recognise", "text"), ("model", "reply"), ("synthesise", "speech"))):
    x = 8 + i * 115
    f.box(x, 14, 96, 52, a, b)
    if i < 3: f.arrow(x + 98, 40, x + 113, 40)
f.box(8, 112, 96, 52, "speech in"); f.arrow(106, 138, 130, 138)
f.box(132, 112, 196, 52, "one model", "audio tokens in and out", "accent"); f.arrow(330, 138, 354, 138)
f.box(356, 112, 96, 52, "speech out")
f.save("Generative AI/Audio and Speech Generation")
