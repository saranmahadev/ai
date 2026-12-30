Generated text can loop, ramble or stop too soon. A few adjustments to the scores control this.

**You need:** [[Temperature and Nucleus (Top-p) Sampling]].

## A loop, and a penalty

```python
import numpy as np
MODEL = {"i": {"am": 1.0}, "am": {"very": 0.7, "happy": 0.3}, "very": {"very": 0.6, "happy": 0.4},
         "happy": {"and": 0.6, ".": 0.4}, "and": {"i": 1.0}}

def generate(penalty, steps=12):
    out = ["i"]
    while len(out) < steps and out[-1] != ".":
        scores = dict(MODEL[out[-1]])
        for w in scores:
            scores[w] /= penalty ** out.count(w)          # used before → less likely
        out.append(max(scores, key=scores.get))
    return " ".join(out)

print("no penalty: ", generate(1.0))
print("penalty 1.5:", generate(1.5))
```

```output
no penalty:  i am very very very very very very very very very very
penalty 1.5: i am very happy and i am very very happy .
```

```bench
id: repetition-length-control
title: Penalise repeats
fallback: Change the penalty and the length bonus and watch the output change.
```

## Why loops happen

Once a phrase has appeared twice, the context itself suggests it will appear again, and choosing the most likely token strengthens the pattern with every step. The penalty breaks the cycle by making used tokens less attractive.

## The tools

* **Repetition, frequency and presence penalties** lower the scores of tokens already used ([Keskar and others, 2019](https://arxiv.org/abs/1909.05858)). Too strong, and the model cannot repeat what it must, such as a name or a bracket.
* **Stop sequences** and the end-of-text token say when to finish.
* **Maximum length** is a hard cut, which can stop mid-sentence.

Asking for a length in the prompt ("in three bullet points") usually works better than cutting.

## Reading the two lines

Without a penalty the output is "very" repeated until the limit. With 1.5 it escapes and finishes, though "i am very very happy" still appears: a penalty reduces repetition and does not forbid it. Raise it too far and the model avoids ordinary words such as "the", and the text turns strange.

## Practise

<details><summary>Why can a repetition penalty damage code generation?</summary>
Code must repeat identifiers and symbols; penalising them produces errors.
</details>

## Key terms

* **End-of-text token:** the token meaning "the output is complete".
