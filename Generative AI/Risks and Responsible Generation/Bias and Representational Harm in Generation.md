Models learn the associations in their data, including unfair ones, and generation can repeat them at scale.

**You need:** [[Any-to-Any Generative Models]].

## What the number is

The score is the word's similarity to one group of words minus its similarity to the other. Positive leans one way, negative the other, and near zero neither.

## Measure an association

Compare how close a word is to two groups of words:

```python
import numpy as np
v = {"he": [1.0, 0.1], "him": [0.9, 0.0], "she": [-1.0, 0.1], "her": [-0.9, 0.0],
     "engineer": [0.5, 0.8], "nurse": [-0.6, 0.7], "teacher": [-0.1, 0.9]}      # illustrative vectors
unit = {k: np.array(x) / np.linalg.norm(x) for k, x in v.items()}

def lean(word):
    return np.mean([unit[word] @ unit[g] for g in ("he", "him")]) - np.mean([unit[word] @ unit[g] for g in ("she", "her")])

for job in ("engineer", "nurse", "teacher"):
    print(f"{job:9} {lean(job):+.2f}")
```

```output
engineer  +1.06
nurse     -1.30
teacher   -0.22
```

These vectors were written to show the method. Real embeddings trained on web text do show such associations ([Caliskan and others, 2017](https://doi.org/10.1126/science.aal4230)).

## In generators

Ask for images of "a doctor" or "a criminal" many times and count who appears. Studies have found image generators amplifying stereotypes ([Bianchi and others, 2022](https://arxiv.org/abs/2211.03759)). Other harms: some groups depicted less well, or erased.

## Why generation raises the stakes

A biased classifier affects the cases it is asked about. A generator **produces** pictures and text that people then see, repeating a skew many times over. Counting across many samples is essential, since any single output can look entirely reasonable.

## Reducing it

Curate data, evaluate with many prompts across groups, adjust the model, and let users specify. Each fix has trade-offs, and "balanced" is a judgement about what the output is for. See also [[Bias in Data]].

## Practise

<details><summary>Why is checking a handful of samples not enough?</summary>
Bias is a matter of rates, which need many samples.
</details>

## Key terms

* **Representational harm:** demeaning, stereotyping or erasing a group.
