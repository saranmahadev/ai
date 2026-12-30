A general model can be trained **further** on text from one field, such as law or a company's code.

**You need:** [[Causal Language Modeling as a Pretraining Objective]] and [[Perplexity as a Generation Metric]].

## Why not train from scratch

A general model already knows the language. A small amount of domain text can then teach terms and style, which would be far too little to build a model from nothing.

## Gain and loss, measured

A bigram model, general text, then more and more weight on medical text:

```python
import math
from collections import Counter
general = "the cat sat on the mat . the dog ran to the park . the sun is warm today .".split()
medical = "the patient has a fever . the patient takes the drug . the dose is low .".split()
V = len(set(general + medical))

def counts(tokens):
    return Counter(zip(tokens, tokens[1:])), Counter(tokens[:-1])

def perplexity(model, text):
    pairs, firsts = model
    logs = [math.log((pairs[a, b] + 0.1) / (firsts[a] + 0.1 * V)) for a, b in zip(text, text[1:])]
    return math.exp(-sum(logs) / len(logs))

for extra in (0, 1, 5, 25):
    pg, fg = counts(general)
    pm, fm = counts(medical)
    model = (Counter({k: pg[k] + extra * pm[k] for k in pg | pm}), Counter({k: fg[k] + extra * fm[k] for k in fg | fm}))
    print(f"medical weight {extra:2}: medical {perplexity(model, medical):4.1f}   general {perplexity(model, general):4.1f}")
```

```output
medical weight  0: medical 22.4   general  3.5
medical weight  1: medical  3.6   general  3.8
medical weight  5: medical  1.9   general  4.9
medical weight 25: medical  1.5   general  7.4
```

The new domain improves and the old one degrades: **forgetting** ([[Catastrophic Forgetting in Fine-Tuning]]).

## Reading the trade-off

Perplexity on medical text falls from 22.4 to 1.5 as its weight grows, while general text worsens from 3.5 to 7.4. A weight of 1 gets most of the gain (3.6) for almost no loss (3.8). The curve's shape is typical: the first mixing helps a great deal, pushing further costs more than it gains. A bigram model exaggerates the effect, but real fine-tuning shows the same tension.

## Doing it well

Mix in some general data, use a low learning rate, and test **both** domains. For facts that change, retrieval ([[RAG]]) is often better than training.

## Practise

<details><summary>How is this different from instruction tuning?</summary>
It uses plain documents and the next-token loss; instruction tuning uses examples of requests and good responses.
</details>

## Key terms

* **Domain adaptation:** specialising a model to a kind of text.
