**Perplexity** says how surprised a language model is by a text. Lower means more predictable, which is not the same as better.

**You need:** [[Self-Consistency and Best-of-N Sampling]].

$$\text{perplexity} = \exp\Big(-\frac1N \sum_{i=1}^{N} \log p(w_i \mid \text{previous})\Big)$$

## Reading the formula

It is the average surprise per word, turned back into "how many equally likely choices". A perplexity of 10 means the model was as unsure as picking among 10 words.

## Compute it

A bigram model trained on a few sentences:

```python
import math
from collections import Counter
train = "the cat sat on the mat . the dog sat on the rug . the cat saw the dog .".split()
pairs, firsts, vocab = Counter(zip(train, train[1:])), Counter(train[:-1]), len(set(train))

def perplexity(text):
    w = text.split()
    logs = [math.log((pairs[a, b] + 0.1) / (firsts[a] + 0.1 * vocab)) for a, b in zip(w, w[1:])]
    return math.exp(-sum(logs) / len(logs))

for name, text in (("sensible", "the dog sat on the mat ."),
                   ("new but sensible", "the rug saw the cat ."),
                   ("scrambled", "mat the on sat dog the ."),
                   ("stuck in a loop", "the cat sat on the cat sat on the cat sat on the")):
    print(f"{name:17} {perplexity(text):5.1f}")
```

```output
sensible            2.4
new but sensible    7.2
scrambled          36.1
stuck in a loop     2.0
```

The loop scores **best**. Perplexity rewards predictability, and repetition is predictable.

## Reading the four lines

A sensible sentence scores 2.4 and a new but sensible one 7.2, so unfamiliarity raises it even when the text is fine. Scrambled words score 36.1. The loop, at 2.0, beats everything. So it can rank a model's fluency on fixed text, and cannot be used to pick the best **output**.

## Use and limits

Good for comparing language models on the **same** held-out text with the same tokenizer. It says nothing about truth, usefulness or repetition, and numbers from different tokenizers cannot be compared.

## Practise

<details><summary>Can perplexity judge whether an answer is correct?</summary>
No. A fluent false sentence can be very predictable.
</details>

## Key terms

* **Held-out text:** text the model did not train on.
