A Transformer needs a sequence of vectors. Images, sound and more can be cut into pieces that play the role of tokens.

**You need:** [[Tensors and Shapes]] and [[Byte Pair Encoding]].

![An image is cut into square patches, and the patches become a sequence.](_figures/patches.svg)

## The common move

Attention only needs a list of vectors. For any kind of data, the question is what one piece should be: small enough to keep detail, large enough to keep the list short.

## Continuous patches

Cut an image into squares and flatten each:

```python
import numpy as np
image = np.arange(8 * 8 * 3).reshape(8, 8, 3)
size = 4
patches = image.reshape(8 // size, size, 8 // size, size, 3).swapaxes(1, 2).reshape(-1, size * size * 3)
print("image", image.shape, "→", patches.shape[0], "patches of", patches.shape[1], "numbers")
for height, width, p in ((224, 224, 16), (1024, 1024, 16)):
    print(f"{height}×{width} with {p}×{p} patches: {(height // p) * (width // p):,} tokens")
```

```output
image (8, 8, 3) → 4 patches of 48 numbers
224×224 with 16×16 patches: 196 tokens
1024×1024 with 16×16 patches: 4,096 tokens
```

A linear layer maps each patch to the model's width ([[Vision Transformers]]).

## Reading the counts

Doubling the side of an image gives four times as many patches. Here the side grows about 4.6 times, and the patches from 196 to 4,096. Attention then compares every pair of them. Patches go **into** a model as continuous vectors. To get images **out** by next-token prediction, there must be a finite list to choose from, which is what the codebook provides, losing some detail in the rounding.

## Discrete codes

To **generate** images or audio with the same next-token machinery as text, map each piece to an entry of a learned codebook ([[Competitive Learning and Vector Quantization]]; [VQ-VAE](https://arxiv.org/abs/1711.00937), [SoundStream](https://arxiv.org/abs/2107.03312)):

```python
rng = np.random.default_rng(0)
codebook = rng.normal(size=(8, 4))
vectors = codebook[[3, 1, 6]] + rng.normal(0, 0.1, (3, 4))
codes = ((vectors[:, None] - codebook[None]) ** 2).sum(2).argmin(1)
print("continuous vectors → token ids", codes.tolist())
```

```output
continuous vectors → token ids [3, 1, 6]
```

## Practise

<details><summary>What does doubling image width and height do to the token count?</summary>
Multiplies it by four.
</details>

## Key terms

* **Patch:** a small square of an image treated as one token.
