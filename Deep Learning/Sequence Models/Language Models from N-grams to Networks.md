A **language model** gives the probability of the next symbol given those before it. That one task, done well enough, is what today's large models are trained on.

**You need:** [[Conditional Probability]], [[Entropy]] and [[Softmax and Cross-Entropy in Practice]].

## Counting

By the chain rule, the probability of a text is a product of next-symbol probabilities. An **n-gram** model assumes only the last n − 1 symbols matter, and estimates them by counting.

```python
import numpy as np
from collections import Counter

text = ("the cat sat on the mat. the dog sat on the log. "
        "a cat ran to the dog. a dog ran to the cat. the cat saw a log. ") * 20
chars = sorted(set(text))
ix = {c: i for i, c in enumerate(chars)}
split = len(text) * 3 // 4
train, test = text[:split], text[split:]

def perplexity(n, k=0.1):
    grams = Counter(train[i:i + n] for i in range(len(train) - n + 1))
    contexts = Counter(train[i:i + n - 1] for i in range(len(train) - n + 1))
    bits = [-np.log2((grams[test[i - n + 1:i + 1]] + k) / (contexts[test[i - n + 1:i]] + k * len(chars)))
            for i in range(n - 1, len(test))]
    return 2 ** np.mean(bits)

print("alphabet:", len(chars), "characters")
for n in (1, 2, 3, 5, 8):
    print(f"{n}-gram perplexity {perplexity(n):5.2f}")
```

```output
alphabet: 16 characters
1-gram perplexity 10.77
2-gram perplexity  2.62
3-gram perplexity  1.43
5-gram perplexity  1.27
8-gram perplexity  1.17
```

**Perplexity** is the effective number of choices the model is unsure between. More context helps enormously on this repetitive text.

## Reading the perplexities

Guessing each character from frequencies alone is like choosing among about 11. One character of context brings it to 2.6, and seven to 1.17, almost no doubt. That works because the text repeats. In varied text most long contexts occur once or never, and their counts say nothing reliable.

## Why counting hits a wall

* The number of possible contexts grows exponentially with n; most are never seen.
* **Smoothing** (adding k above) gives unseen events some probability but no knowledge.
* "cat" and "dog" are unrelated symbols: nothing learned about one transfers to the other.

## Networks instead of tables

A neural language model maps words to vectors, combines them, and outputs a distribution. Similar words get similar vectors, so knowledge is shared (Bengio and others, [2003](https://jmlr.org/papers/v3/bengio03a.html)). A fixed window is still a limit, which the recurrent networks below remove.

## Practise

<details><summary>Perplexity 1 means what?</summary>
Every next symbol is predicted with certainty.
</details>

## Key terms

* **N-gram:** a run of n consecutive symbols.
* **Perplexity:** two to the power of the average surprise in bits.
