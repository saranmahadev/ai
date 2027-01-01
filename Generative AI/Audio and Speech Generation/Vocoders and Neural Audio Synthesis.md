Many speech systems first produce a spectrogram. A **vocoder** turns it back into a waveform, which means reconstructing the missing **phase**.

**You need:** [[Sound as a Signal]].

## Magnitude and phase

A spectrogram says how strong each frequency is in each window, and drops **where in its cycle** each wave is. Overlapping windows must agree where they overlap, and random phases do not, which sounds rough.

## What phase does

```python
import numpy as np
rate = 8000                                              # samples per second
t = np.arange(rate) / rate                               # one second
window, hop = 256, 64
hann = np.hanning(window)

def stft(x):
    frames = np.array([x[i:i + window] * hann for i in range(0, len(x) - window + 1, hop)])
    return np.fft.rfft(frames, axis=1)

def istft(S):
    out, norm = np.zeros(hop * (len(S) - 1) + window), np.zeros(hop * (len(S) - 1) + window)
    for k, frame in enumerate(np.fft.irfft(S, window, axis=1)):
        out[k * hop:k * hop + window] += frame * hann
        norm[k * hop:k * hop + window] += hann ** 2
    return out / np.maximum(norm, 1e-8)

x = np.sin(2 * np.pi * (200 * t + 300 * t ** 2))         # a rising tone
target = np.abs(stft(x))

def error(y):
    return np.linalg.norm(np.abs(stft(y)) - target) / np.linalg.norm(target)

rng = np.random.default_rng(0)
phase = np.exp(2j * np.pi * rng.random(target.shape))
print(f"random phase:        error {error(istft(target * phase)):.3f}")
```

```output
random phase:        error 0.616
```

## Griffin–Lim: guess, check, repeat

Turn the guess into audio, take its spectrogram, keep that **phase**, restore the known magnitudes, and repeat (Griffin and Lim, 1984):

```python
for i in range(1, 101):
    y = istft(target * phase)
    phase = np.exp(1j * np.angle(stft(y)))
    if i in (1, 10, 100):
        print(f"after {i:3} iterations: error {error(istft(target * phase)):.3f}")
```

```output
after   1 iterations: error 0.378
after  10 iterations: error 0.223
after 100 iterations: error 0.078
```

It works, but speech rebuilt this way sounds hollow.

## Reading the errors

Random phase gives 0.616. Griffin–Lim reaches 0.078 after 100 rounds by repeatedly forcing consistency between windows while keeping the known magnitudes. It finds **a** consistent signal, not necessarily the original one. A neural vocoder has heard real audio and can fill in what natural sound looks like.

## Neural vocoders

A network learns the mapping from real recordings. [WaveNet](https://arxiv.org/abs/1609.03499) (2016) predicted one sample at a time with great quality and very slowly; GAN vocoders such as [HiFi-GAN](https://arxiv.org/abs/2010.05646) generate whole stretches at once, far faster than real time.

Newer systems use a [[Neural Audio Codecs|neural codec]], which encodes audio into discrete tokens and decodes them again ([SoundStream](https://arxiv.org/abs/2107.03312)).

## Practise

<details><summary>Why is one-sample-at-a-time generation slow?</summary>
Audio has tens of thousands of samples per second, each needing a pass through the network.
</details>

## Key terms

* **Phase:** where in its cycle each frequency is.
