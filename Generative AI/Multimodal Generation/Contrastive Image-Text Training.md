To connect pictures and words, train two encoders so that **matching pairs are close** and all other pairs in the batch are far apart.

**You need:** [[Multimodal Transformers as an Architecture Pattern]] and [[Contrastive Learning]].

## How one batch teaches

In a batch of N pairs, each image has one right caption and N − 1 wrong ones that come free. The loss raises the right pair's similarity and lowers the others', in both directions. Larger batches give harder negatives.

## Train it

Synthetic "images" and "captions" are two different views of a hidden meaning:

```python
import numpy as np
rng = np.random.default_rng(0)
meaning = rng.normal(size=(600, 8))
image = meaning @ rng.normal(size=(8, 32)) + rng.normal(0, 0.5, (600, 32))
text = meaning @ rng.normal(size=(8, 24)) + rng.normal(0, 0.5, (600, 24))
A, B = rng.normal(0, 0.1, (32, 16)), rng.normal(0, 0.1, (24, 16))       # the two encoders

unit = lambda v: v / np.linalg.norm(v, axis=1, keepdims=True)
def retrieval():
    s = unit(image[500:] @ A) @ unit(text[500:] @ B).T
    return (s.argmax(1) == np.arange(100)).mean()

print(f"right caption out of 100, before: {retrieval():.0%}")
for step in range(600):
    i = rng.choice(500, 64, replace=False)
    u, v = image[i] @ A, text[i] @ B
    un, vn = unit(u), unit(v)
    s = un @ vn.T / 0.1                                        # temperature
    p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
    q = np.exp(s - s.max(0)); q /= q.sum(0)
    g = (p + q - 2 * np.eye(64)) / (2 * 64 * 0.1)              # both directions
    du, dv = g @ vn, g.T @ un
    du = (du - un * (du * un).sum(1, keepdims=True)) / np.linalg.norm(u, axis=1, keepdims=True)
    dv = (dv - vn * (dv * vn).sum(1, keepdims=True)) / np.linalg.norm(v, axis=1, keepdims=True)
    A -= 0.5 * image[i].T @ du
    B -= 0.5 * text[i].T @ dv
print(f"right caption out of 100, after:  {retrieval():.0%}")
```

```output
right caption out of 100, before: 1%
right caption out of 100, after:  100%
```

The test pairs were never trained on: the encoders learned a shared space, not a lookup.

## Reading the result

Before training the right caption is chosen 1 time in 100, which is chance; afterwards every time. The task here is clean by construction. Real captions are loose descriptions, and models trained this way are known to be weak at word order: "a dog biting a man" and "a man biting a dog" can score alike.

## Why it matters

[CLIP](https://arxiv.org/abs/2103.00020) trained this on 400 million web image–text pairs. It classifies new categories by comparing an image with "a photo of a …", and its encoders are used inside generators and vision-language models. It also absorbs the biases of its web data.

## Practise

<details><summary>Why does a larger batch help?</summary>
It gives more non-matching examples, including harder ones.
</details>

## Key terms

* **Shared embedding space:** one space where both modalities are compared.
