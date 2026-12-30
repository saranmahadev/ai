Models sometimes reproduce training data **word for word**, including personal information.

**You need:** [[Copyright and Training Data Provenance]] and [[Perplexity as a Generation Metric]].

## Why it is a privacy problem

A model is often shared far more widely than its training data. Anything it can recite has effectively been shared with everyone who can query it, and it cannot easily be removed afterwards.

## It comes from repetition

```python
from collections import Counter
documents = ["the weather is nice today"] * 3 + ["my secret code is 4921", "the train is late today"]
words = [d.split() for d in documents]
table = Counter((tuple(w[i:i + 2]), w[i + 2]) for w in words for i in range(len(w) - 2))

def complete(prompt):
    out = prompt.split()
    while True:
        options = {n: c for (ctx, n), c in table.items() if ctx == tuple(out[-2:])}
        if not options:
            return " ".join(out)
        out.append(max(options, key=options.get))

print(complete("my secret"))
```

```output
my secret code is 4921
```

A string seen once can be recalled exactly if nothing else competes with it.

## Found in real models

Researchers extracted verbatim text, including contact details, from GPT-2 ([Carlini and others, 2021](https://arxiv.org/abs/2012.07805)) and near copies of training images from diffusion models ([2023](https://arxiv.org/abs/2301.13188)). Duplicated data is memorised far more often.

A **membership inference** attack asks whether a given record was in the training set, using the fact that training examples tend to get unusually low loss.

## Reading membership inference

The attacker does not need the text to be recited. If the model finds a record noticeably less surprising than similar records it never saw, that is evidence it was trained on. Merely learning that someone's record was in a medical data set can itself be harmful.

## Defences

Deduplicate, remove personal data before training, filter output against training text, and use [[Privacy and Differential Privacy|differential privacy]] where the data is sensitive.

## Practise

<details><summary>Why should secrets not be put into fine-tuning data?</summary>
The model may repeat them to anyone who prompts it.
</details>

## Key terms

* **Memorization:** storing specific training examples, not general patterns.
