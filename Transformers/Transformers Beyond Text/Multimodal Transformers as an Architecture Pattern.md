Once text, images and sound are all sequences of vectors, one Transformer can attend across them.

**You need:** [[Vision Transformers]] and [[Token Embeddings and Embedding Scaling]].

![Image patches and words are each turned into vectors of the same width and joined into one sequence.](_figures/multimodal.svg)

## The question that separates them

When should the two kinds of data be allowed to influence each other: in every layer, only when the text asks, or only at the very end? Earlier mixing gives finer interaction and costs more.

## Three designs

| Design | How the modalities meet |
| --- | --- |
| one stream | concatenate all tokens and use self-attention |
| cross-attention | text queries attend to image features |
| two towers | separate encoders, compared only at the end |

## One stream

```python
import numpy as np
rng = np.random.default_rng(0)
d = 64
patches = rng.normal(size=(196, 48)) @ rng.normal(0, 0.1, (48, d))     # image patches, projected
words = rng.normal(size=(12, d))                                        # word embeddings
kind = rng.normal(0, 0.1, (2, d))                                       # marks which modality
sequence = np.concatenate([patches + kind[0], words + kind[1]])
n = len(sequence)
print("one sequence:", sequence.shape)
print(f"attention pairs {n * n:,}, of which text to image {12 * 196:,}")
```

```output
one sequence: (208, 64)
attention pairs 43,264, of which text to image 2,352
```

Images usually contribute far more tokens than the text, and so most of the cost.

## Two towers, contrastive

CLIP trains an image encoder and a text encoder so that matching pairs are close ([Radford and others, 2021](https://arxiv.org/abs/2103.00020)):

```python
image = rng.normal(size=(4, 16))
text = image + rng.normal(0, 0.5, (4, 16))                  # matching captions
unit = lambda v: v / np.linalg.norm(v, axis=1, keepdims=True)
similarity = unit(image) @ unit(text).T
print(np.round(similarity, 2))
print("best caption per image:", similarity.argmax(1).tolist())
```

```output
[[ 0.81 -0.38 -0.35  0.05]
 [-0.48  0.95  0.15 -0.18]
 [-0.18  0.23  0.85  0.38]
 [-0.09 -0.05  0.47  0.91]]
best caption per image: [0, 1, 2, 3]
```

```bench
id: multimodal-attention
title: Across modalities
fallback: See which image patches a word attends to in a joint sequence.
```

## Reading the similarity table

Rows are images and columns captions. The largest value in each row is on the diagonal, 0.81, 0.95, 0.85 and 0.91, so each image picks its own caption. Image 4 also scores 0.47 with caption 3, a near miss. Two towers allow all captions to be encoded once and compared cheaply, which is what makes search over millions of images practical.

## Practise

<details><summary>Which design allows searching millions of images by text quickly?</summary>
Two towers: image vectors are computed once and stored.
</details>

## Key terms

* **Modality:** a kind of input such as text, image or audio.
