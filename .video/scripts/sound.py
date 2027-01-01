"""The sound under a film: narration + a quiet synthesised bed + soft effects at the scenes' cues -> mix.wav.

Everything is generated here from sine waves and seeded noise, so there is no music licence to track.
"""
import json, pathlib, sys
import numpy as np
import soundfile as sf

RATE = 48000
out = pathlib.Path(sys.argv[1])
timing, cues = json.loads((out / "timing.json").read_text()), json.loads((out / "cues.json").read_text())
n = int(timing["duration"] * RATE)
t = np.arange(n) / RATE
rng = np.random.default_rng(3)
hz = lambda midi: 440 * 2 ** ((midi - 69) / 12)

# Narration, resampled from 24 kHz by linear interpolation at exactly twice the rate.
voice, rate = sf.read(out / "narration.wav", dtype="float64")
voice = np.interp(np.arange(len(voice) * 2) / 2, np.arange(len(voice)), voice)[:n] if rate * 2 == RATE else sys.exit(f"unexpected rate {rate}")
voice = np.pad(voice, (0, n - len(voice)))
voice *= 0.16 / np.sqrt(np.mean(voice[np.abs(voice) > 0.02] ** 2))

# The bed: four slow chords of soft tones, each fading into the next.
CHORDS = [(50, 57, 64, 66), (47, 54, 62, 66), (43, 55, 59, 66), (45, 52, 61, 64)]
HOLD = 12.0
bed = np.zeros((n, 2))
for i in range(int(timing["duration"] / HOLD) + 2):
    a, b = max(0, int((i * HOLD - 4) * RATE)), min(n, int((i * HOLD + HOLD + 4) * RATE))
    if a >= b:
        continue
    x = t[a:b]
    shape = np.clip((x - (i * HOLD - 4)) / 8, 0, 1) * np.clip(((i + 1) * HOLD + 4 - x) / 8, 0, 1)
    shape = np.sin(shape * np.pi / 2) ** 2
    for k, m in enumerate(CHORDS[i % 4]):
        for side, drift in ((0, -0.12), (1, 0.12)):
            f = hz(m) + drift
            tone = np.sin(2 * np.pi * f * x + k) + 0.22 * np.sin(4 * np.pi * f * x) + 0.06 * np.sin(6 * np.pi * f * x)
            bed[a:b, side] += tone * shape * (0.8 + 0.2 * np.sin(2 * np.pi * x / (7 + k))) / (1 + k * 0.35)
bed *= 0.011 / np.sqrt(np.mean(bed ** 2))
# Dip the bed a little under speech.
level = np.convolve(np.abs(voice[::480]), np.ones(60) / 60, "same")
bed *= (1 - 0.45 * np.clip(np.interp(np.arange(n) / 480, np.arange(len(level)), level) / 0.05, 0, 1))[:, None]


def smooth(x, size):
    return np.convolve(x, np.ones(size) / size, "same")


def effect(kind, when):
    chord = CHORDS[int(when / HOLD) % 4]
    if kind == "tick":
        x = np.arange(int(0.06 * RATE)) / RATE
        return 0.05 * (np.sin(2 * np.pi * 820 * x) * np.exp(-x * 110) + 0.3 * smooth(rng.normal(size=len(x)), 6) * np.exp(-x * 260))
    if kind == "note":
        x, f = np.arange(int(1.1 * RATE)) / RATE, hz(chord[3] + 12)
        return 0.045 * np.minimum(1, x / 0.004) * (np.sin(2 * np.pi * f * x) * np.exp(-x * 5) + 0.35 * np.sin(2 * np.pi * f * 3.9 * x) * np.exp(-x * 22))
    if kind == "low":
        x, f = np.arange(int(0.35 * RATE)) / RATE, hz(chord[0] + 12)
        return 0.07 * np.minimum(1, x / 0.004) * np.sin(2 * np.pi * f * x) * np.exp(-x * 15)
    if kind == "sweep":
        x = np.arange(int(0.9 * RATE)) / RATE
        noise = smooth(smooth(rng.normal(size=len(x)), 40), 40)
        return 0.022 * noise / np.std(noise) * np.sin(np.pi * x / 0.9) ** 3
    sys.exit(f"unknown sound {kind}")


fx = np.zeros(n)
for c in cues:
    s = effect(c["kind"], c["t"]) * c["gain"]
    a = int(c["t"] * RATE)
    s = s[: max(0, n - a)]
    fx[a:a + len(s)] += s

edge = np.clip(t / 1.5, 0, 1) * np.clip((timing["duration"] - t) / 2.5, 0, 1)
mix = voice[:, None] + (bed + fx[:, None]) * edge[:, None]
mix *= min(1, 0.89 / np.abs(mix).max())
sf.write(out / "mix.wav", mix, RATE, subtype="PCM_16")
print(f"sound: peak {np.abs(mix).max():.2f}, {len(cues)} effects")
