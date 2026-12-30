Models now generate training data for models. Used with care it helps; recycled blindly it degrades.

**You need:** [[Continued Pretraining and Domain Adaptation]] and [[Diversity and Mode Collapse in Generation]].

## Collapse in miniature

Each generation learns word frequencies from a finite sample written by the one before:

```python
import numpy as np
rng = np.random.default_rng(0)
p = 1 / np.arange(1, 101) ** 1.2
p /= p.sum()                                   # 100 words, a few common and many rare
current = p.copy()
for generation in range(1, 31):
    sample = rng.multinomial(1000, current)
    current = sample / sample.sum()
    if generation in (1, 5, 15, 30):
        print(f"generation {generation:2}: {np.sum(current > 0):3} of 100 words survive")
```

```output
generation  1:  84 of 100 words survive
generation  5:  58 of 100 words survive
generation 15:  36 of 100 words survive
generation 30:  28 of 100 words survive
```

A word that happens not to appear is gone for good, so the **rare** things vanish first. [Shumailov and others (2024)](https://doi.org/10.1038/s41586-024-07566-y) showed this for language models trained recursively.

```bench
id: synthetic-data-collapse
title: Recycle the data
fallback: Train generation after generation on the previous one's output and watch the variety shrink.
```

## When it works

Synthetic data is useful when it is **checked**: verified maths solutions, code that passes tests, rewrites of trusted sources, and mixed with real data rather than replacing it. Microsoft's [textbook-style data](https://arxiv.org/abs/2306.11644) is one example.

## Practise

<details><summary>What makes synthetic code especially usable?</summary>
It can be run and tested, so bad examples are filtered out.
</details>

## Key terms

* **Model collapse:** loss of variety from training on model output.
