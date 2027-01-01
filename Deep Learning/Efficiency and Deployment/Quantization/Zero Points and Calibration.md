The simplest quantization puts zero in the middle of the ruler. When your values are all on one side, half the ruler is wasted. And when the values depend on the input, you must guess the ruler's length before seeing them.

**You need:** [[Quantization]].

## Half a ruler, unused

The basic mapping is **symmetric**: its marks run from −127 to 127. That suits weights, which are usually spread evenly around zero. But after a ReLU no value is negative, so every mark from −127 to −1 is never used.

An **asymmetric** mapping slides the ruler so that its marks cover only the range you have. It needs one more number, the **zero point**: the integer that stands for 0.

```python
import numpy as np
a = np.array([0.0, 0.2, 1.5, 3.0, 6.0])          # activations after a ReLU: never negative

sym = np.abs(a).max() / 127                      # signed range, half of it unused
asym = (a.max() - a.min()) / 255                 # unsigned range fitted to the data
zero_point = int(round(-a.min() / asym))
stored = np.round(a / asym).astype(int) + zero_point
print("symmetric step ", round(float(sym), 4))
print("asymmetric step", round(float(asym), 4), " zero point", zero_point)
print("stored         ", stored)
print("recovered      ", np.round((stored - zero_point) * asym, 3))
```

```output
symmetric step  0.0472
asymmetric step 0.0235  zero point 0
stored          [  0   8  64 128 255]
recovered       [0.    0.188 1.506 3.012 6.   ]
```

The step is half as large, so the worst error is half as large too. Here the smallest value is 0, so the zero point is 0 as well. For a range of −1 to 3, a quarter of the marks would fall below zero and the zero point would be 64.

Why must zero have a mark of its own? Because networks are full of exact zeros, from padding and from ReLU. If 0 came back as 0.01, that small error would be added in thousands of places at once.

## The range you have not seen

Weights are fixed, so their range can be looked up. **Activations**, the values flowing through the network, change with every input. Their ruler has to be chosen in advance, by running some sample data through the model and watching. This is **calibration**.

Everything then rests on the sample:

```python
rng = np.random.default_rng(0)
usual = np.abs(rng.normal(0, 1.0, 5000))               # activations on ordinary inputs
loud = np.abs(rng.normal(0, 2.5, 5000))                # a kind of input nobody sampled

def error(values, top):
    s = top / 255
    back = np.clip(np.round(values / s), 0, 255) * s   # anything above the top mark is cut off
    return np.abs(values - back).mean()

for name, sample in (("ordinary inputs only", usual), ("both kinds", np.r_[usual, loud])):
    top = sample.max()
    print(f"calibrated on {name:21} top {top:5.2f}   error: ordinary {error(usual, top):.4f}, loud {error(loud, top):.4f}")
```

```output
calibrated on ordinary inputs only  top  3.90   error: ordinary 0.0038, loud 0.1359
calibrated on both kinds            top  8.70   error: ordinary 0.0085, loud 0.0084
```

Calibrated on ordinary inputs, the ruler ends too soon. The loud inputs run off its end, are cut down to the top mark, and come back many times less accurate. Nothing warns you: the test on ordinary inputs looks perfect.

With both kinds in the sample, the loud inputs are fine, and the ordinary ones pay a little, since the same marks are spread over a longer ruler.

## What to do about it

* **Calibrate on real inputs,** a few hundred of them, including the unusual kinds: other languages, long documents, dark photographs.
* **Or measure as you go.** *Dynamic* quantization works out the range for each input while the model runs. It is slower and cannot be caught out by a surprise.
* **Quantize only the weights** if speed of arithmetic is not the bottleneck. Many language models are run with 4-bit weights and 16-bit activations, which avoids the whole question.

## Practise

<details><summary>Values range from −2 to 6 and you have 256 levels, 0 to 255. What are the scale and the zero point?</summary>
The scale is 8 / 255 ≈ 0.031, and zero sits 2 / 0.031 ≈ 64 marks up, so the zero point is 64.
</details>

<details><summary>A speech model quantized with studio recordings fails in noisy streets. What do you suspect?</summary>
Calibration. Street noise produces activations outside the range measured on clean audio, and they are cut off.
</details>

## Key terms

* **Zero point:** the integer that represents the value 0.
* **Calibration:** choosing quantization ranges by running sample inputs.
