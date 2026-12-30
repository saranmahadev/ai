Sound is air pressure changing over time. A computer stores it as many **samples** per second, and usually looks at it as a **spectrogram**: which frequencies are present, moment by moment.

**You need:** [[Tensors and Shapes]].

## Samples and frequencies

```python
import numpy as np
rate = 8000                                              # samples per second
t = np.arange(rate) / rate                               # one second
window, hop = 256, 64
hann = np.hanning(window)

def stft(x):
    frames = np.array([x[i:i + window] * hann for i in range(0, len(x) - window + 1, hop)])
    return np.fft.rfft(frames, axis=1)

tone = np.sin(2 * np.pi * 440 * t) + 0.5 * np.sin(2 * np.pi * 1000 * t)
spectrum = np.abs(np.fft.rfft(tone))
print("strongest frequencies:", sorted(np.argsort(spectrum)[-2:].tolist()), "Hz")
```

```output
strongest frequencies: [440, 1000] Hz
```

The **Fourier transform** splits the signal into sine waves and says how much of each there is.

## The sampling limit

Sampling can only represent frequencies below **half** the sample rate. Higher ones masquerade as lower ones (**aliasing**):

```python
high = np.sin(2 * np.pi * 7000 * t)
print("a 7000 Hz tone sampled at 8000 Hz looks like", int(np.abs(np.fft.rfft(high)).argmax()), "Hz")
```

```output
a 7000 Hz tone sampled at 8000 Hz looks like 1000 Hz
```

## The spectrogram

Take short overlapping windows and transform each:

![A spectrogram: time runs across, frequency upwards, and bright cells show a tone that rises.](_figures/spectrogram.svg)

```python
S = stft(tone)
print(f"{len(tone)} samples → spectrogram of {S.shape[0]} frames × {S.shape[1]} frequency bins")
```

```output
8000 samples → spectrogram of 122 frames × 129 frequency bins
```

Speech models usually use a **mel** spectrogram, with bins spaced as hearing is (finer at low pitch), and keep the **magnitude** but not the **phase**.

## Practise

<details><summary>Why are CDs sampled at 44,100 Hz?</summary>
Human hearing reaches about 20,000 Hz, and the rate must be more than twice that.
</details>

## Key terms

* **Sample rate:** measurements per second.
* **Spectrogram:** frequency content over time.
