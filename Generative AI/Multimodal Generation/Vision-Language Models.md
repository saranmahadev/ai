A **vision-language model** answers questions about images. The common recipe: a vision encoder, a small connector, and a language model.

**You need:** [[Vision Transformers]] and [[Contrastive Image-Text Training]].

![Image patches pass through a vision encoder and a projector into the language model alongside the question.](_figures/vlm.svg)

## Why build on a language model

A trained language model already knows how to answer, explain and follow instructions. Only the ability to read images has to be added, which needs far less data than training everything from scratch.

## The connector

The vision encoder's vectors have a different width and meaning from word embeddings. A small **projector** translates them:

```python
import numpy as np
rng = np.random.default_rng(0)
patches = rng.normal(size=(576, 1024))                  # 24 × 24 patches from the vision encoder
projector = rng.normal(0, 0.03, (1024, 4096))
question = rng.normal(size=(12, 4096))                  # word embeddings

sequence = np.concatenate([patches @ projector, question])
print("the language model reads:", sequence.shape)
print(f"image share of the tokens: {576 / len(sequence):.0%}")
```

```output
the language model reads: (588, 4096)
image share of the tokens: 98%
```

Training often goes in stages: first the projector with the rest frozen, then fine-tuning on image–instruction data ([LLaVA, 2023](https://arxiv.org/abs/2304.08485); [Flamingo, 2022](https://arxiv.org/abs/2204.14198) used cross-attention instead).

## Reading the counts

The image becomes 576 vectors of the language model's width. With the 12 question tokens that makes 588, of which the image is 98%. A short question is a small part of the input, and image detail is limited by the number of patches: tiny text in a large picture may never be legible to the model.

## Where they fail

* **Hallucinating objects** that usually appear in such scenes.
* Reading small text, counting and judging positions.
* Trusting text written **inside** the image as if it were an instruction.

Check with images that break expectations, not only typical ones.

## Practise

<details><summary>Why can a higher resolution help, and what does it cost?</summary>
Small details survive, but the number of image tokens grows with the area.
</details>

## Key terms

* **Projector:** layers mapping vision features into the language model's space.
