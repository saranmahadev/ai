Play three keys on a piano, and the air carries a single jagged wiggle. Your ear hears three notes. The **Fourier transform** does what your ear does: it takes a wiggle apart into the pure waves it is made of.

**You need:** [[Waves and Periodicity]], [[Complex Numbers]] and [[Linear Independence and Basis]].

## How much of this wave is in it?

You know how to ask how much one vector contains of another: take the dot product. So put the signal into a vector, put a pure wave of some frequency into another, and multiply them. If the signal swings in step with the wave, the products are positive and add up. If it does not, they cancel.

Do that for every frequency, and you have the recipe.

One difficulty remains. The signal may contain the wave **shifted**, and a shifted sine can have a dot product of zero with the original. So test with a sine and a cosine together. A complex number holds the two in one: its **size** says how strong the wave is, and its **angle** how far it is shifted.

$$X_k = \sum_{n=0}^{N-1} x_n\, e^{-2\pi i k n / N}$$

For frequency k, this is just the dot product with a wave that goes round k times.

```python
import numpy as np
N = 200
t = np.arange(N) / N                                          # one second, 200 samples
signal = 1.0 * np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 12 * t + 1.0)

def strength(k):
    wave = np.exp(-2j * np.pi * k * t)
    return abs(signal @ wave) * 2 / N

for k in (4, 5, 6, 12, 13):
    print(f"{k:3} swings a second: strength {strength(k):.2f}")
```

```output
  4 swings a second: strength 0.00
  5 swings a second: strength 1.00
  6 swings a second: strength 0.00
 12 swings a second: strength 0.50
 13 swings a second: strength 0.00
```

It finds both waves and their strengths, although one of them was shifted, and nothing at the frequencies beside them.

## It is a change of basis

The N waves are at right angles to each other, and there are as many of them as there are samples. So they form a **basis**. The Fourier transform describes the same vector by other coordinates: not "how loud at each moment", but "how much of each wave". Nothing is lost, and you can go back.

```python
X = np.fft.fft(signal)
print("back to the same signal:", np.allclose(np.fft.ifft(X).real, signal))
```

```output
back to the same signal: True
```

## Why it is worth the trouble

Some things are hard in one description and easy in the other.

**Cleaning.** Noise is spread over all frequencies, and the signal sits on a few. Keep the few:

```python
rng = np.random.default_rng(0)
noisy = signal + rng.normal(0, 1.0, N)
X = np.fft.fft(noisy)
keep = np.abs(X) > 0.4 * np.abs(X).max()
clean = np.fft.ifft(X * keep).real
err = lambda a: np.sqrt(np.mean((a - signal) ** 2))
print(f"error before {err(noisy):.2f}, after {err(clean):.2f}; frequencies kept: {sorted(int(k) for k in np.flatnonzero(keep[:N // 2]))}")
```

```output
error before 0.96, after 0.20; frequencies kept: [5, 12]
```

**Compressing.** MP3 and JPEG drop waves that you would hardly hear or see. JPEG does it for every little square of a picture.

**Sliding filters.** To slide a filter of length m along a signal of length N takes N × m multiplications. In the wave description, the same thing is **one** multiplication per frequency. This is the **convolution theorem**, and for long filters it saves an enormous amount.

## The fast version

Done as written, it takes N² steps: a million samples would need a million million. In 1965 Cooley and Tukey [published](https://doi.org/10.1090/S0025-5718-1965-0178586-1) a way of using the same partial sums again and again. It needs about N log N steps, which is some 50,000 times fewer for a million. This **fast Fourier transform** (FFT) is one of the most used programs in the world.

## Two things to remember

* **You can only see up to half the sampling rate.** With 200 samples a second, nothing above 100 can be told apart from something lower. Filter it out before you sample.
* **It has no sense of time.** A long tone followed by silence, and the same tone in the middle of silence, have the same strengths. For speech and music, cut the signal into short pieces and transform each. The result is a **spectrogram**.

The pieces bring a choice that cannot be avoided: short ones say exactly **when**, and long ones exactly **which note**. You cannot have both.

## Practise

<details><summary>A signal is a constant 3. Which frequency is strong?</summary>
Only frequency 0, the wave that doesn't swing. X₀ is the sum of the samples.
</details>

<details><summary>How many multiplications does the slow way need for 1,000 samples?</summary>
1,000 frequencies times 1,000 samples: a million.
</details>

## Key terms

* **Fourier transform:** the strengths and shifts of the waves that make up a signal.
* **FFT:** a fast way of computing it.
* **Convolution theorem:** sliding a filter over a signal equals multiplying their transforms.
