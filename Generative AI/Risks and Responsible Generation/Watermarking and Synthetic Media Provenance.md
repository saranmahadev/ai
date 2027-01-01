How can anyone tell that something was generated? Two approaches: hide a **signal** in the output, or attach a signed **record** of its origin.

**You need:** [[Memorization and Training Data Leakage]].

*Last reviewed January 2027.*

## How detection works

Without the watermark, about half of the words would fall in the green half by chance. The detector counts green words and asks how unlikely that count is. No model is needed, only the key.

## A text watermark

Use the previous word to split the vocabulary into a "green" and a "red" half, and nudge generation towards green ([Kirchenbauer and others, 2023](https://arxiv.org/abs/2301.10226)):

```python
import numpy as np
rng = np.random.default_rng(0)
V = 1000
green = rng.random((V, V)) < 0.5                    # which next words are green, for each previous word

def generate(length, strength):
    out = [0]
    for _ in range(length):
        scores = rng.normal(0, 1.5, V) + strength * green[out[-1]]
        p = np.exp(scores - scores.max())
        out.append(int(rng.choice(V, p=p / p.sum())))
    return out

def z_score(tokens):
    n = len(tokens) - 1
    hits = sum(green[a, b] for a, b in zip(tokens, tokens[1:]))
    return (hits - 0.5 * n) / (0.25 * n) ** 0.5

for strength in (0, 2):
    for length in (20, 200):
        print(f"strength {strength}, {length:3} words: z = {z_score(generate(length, strength)):5.1f}")
```

```output
strength 0,  20 words: z =  -0.9
strength 0, 200 words: z =   0.3
strength 2,  20 words: z =   3.1
strength 2, 200 words: z =  10.3
```

A large z means "far more green words than chance". It needs enough text, and only the key holder can test it.

```bench
id: watermark-detect
title: Find the signal
fallback: Change the watermark strength and length and see the detection score.
```

## Reading the z values

With strength 0 the values stay near 0. With the watermark, 20 words give z = 3.1, already unusual, and 200 words give 10.3, practically impossible by chance. Stronger nudging is easier to detect and bends the text more. Text with little choice in it, such as code or quotations, can carry little signal.

## Limits

Paraphrasing or translating weakens or removes it, and unmarked models exist. **Not detecting** a watermark proves nothing. Detectors that guess from style alone make many false accusations and should not be used to judge people.

## Signed provenance

[C2PA Content Credentials](https://c2pa.org) attach a signed history to a file. It can be stripped, but cannot be altered without detection.

## The law

In the EU, the AI Act's transparency duties for AI-generated content apply from 2 August 2026, including marking outputs in a machine-readable way. Generators already on the market before that day had until 2 December 2026 to add the marks, under an [amendment](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act) of July 2026. Rules change, and this is not legal advice.

## Practise

<details><summary>An image has no credential. Is it fake?</summary>
Unknown. Most authentic images have none.
</details>

## Key terms

* **Watermark:** a hidden statistical signal in generated content.
