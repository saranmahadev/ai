"""Diagrams for Generative AI: a spectrogram and a text-to-speech pipeline."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Generative AI/Audio and Speech Generation"
f = Figure("spectrogram", 440, 190)
for t in range(24):
    peak = 1 + round(t * 6 / 23)                          # a rising tone
    for k in range(9):
        style = "fill" if k == peak else ("accent" if abs(k - peak) == 1 else "soft")
        f.rect(60 + t * 15, 144 - k * 15, 13, 13, style, 2)
f.text(240, 180, "time →", 12, "muted")
f.text(48, 90, "Hz ↑", 12, "muted", "end")
f.save(FOLDER)

f = Figure("tts", 440, 70)
for x, w, label in ((10, 60, "text"), (96, 96, "phonemes"), (218, 112, "spectrogram"), (356, 76, "audio")):
    f.box(x, 16, w, 38, label, style="soft", size=12)
for a, b in ((70, 94), (192, 216), (330, 354)):
    f.arrow(a, 35, b, 35)
f.save(FOLDER)
