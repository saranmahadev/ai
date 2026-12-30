Images, sound, text and graphs look unlike each other. Deep learning handles them by turning each into **arrays of vectors** and reusing the same building blocks.

**You need:** [[CNN Architectures: From LeNet to ResNet]] and [[Multi-Head Attention]].

## Everything becomes a sequence of vectors

```python
import numpy as np
rng = np.random.default_rng(0)

image = rng.random((224, 224, 3))
patches = image.reshape(14, 16, 14, 16, 3).swapaxes(1, 2).reshape(196, -1)

rate = 16000
t = np.arange(rate) / rate
sound = np.sin(2 * np.pi * (200 + 300 * t) * t)                       # a rising tone, one second
frames = np.stack([sound[i:i + 400] for i in range(0, rate - 399, 160)])
spectrum = np.abs(np.fft.rfft(frames * np.hanning(400)))

vocabulary = {w: i for i, w in enumerate("the cat sat on mat".split())}
table = rng.normal(size=(len(vocabulary), 512))
text = table[[vocabulary[w] for w in "the cat sat on the mat".split()]]

for name, x in (("image patches", patches), ("sound frames", spectrum), ("text tokens", text)):
    print(f"{name:14} {x.shape[0]:3} vectors of size {x.shape[1]}")
print("strongest frequency, start and end:", int(spectrum[0].argmax() * 40), "Hz →", int(spectrum[-1].argmax() * 40), "Hz")
```

```output
image patches  196 vectors of size 768
sound frames    98 vectors of size 201
text tokens      6 vectors of size 512
strongest frequency, start and end: 200 Hz → 800 Hz
```

A linear layer then maps each to the model's width, and a Transformer can process any of them, or a mixture ([Dosovitskiy and others, 2020](https://arxiv.org/abs/2010.11929); [Whisper, 2022](https://arxiv.org/abs/2212.04356)).

## What still differs

| | Images | Audio | Text | Graphs |
| --- | --- | --- | --- | --- |
| Structure | 2-D grid | time | token order | given links |
| Typical first step | patches or convolutions | spectrogram | tokenizer | node features |
| Special difficulty | resolution cost | long, noisy signals | ambiguity, long context | varying size |

Augmentations, metrics and data problems also differ. [[CLIP and Shared Embedding Spaces]] joins two modalities.

## Practise

<details><summary>What must each modality supply before a Transformer can read it?</summary>
A sequence of vectors, with some indication of position.
</details>

## Key terms

* **Modality:** a kind of data, such as image or sound.
