What a model can do is bounded by what it read. Building that reading list is a large engineering job.

**You need:** [[What Is a Language Model]].

![Raw crawl passes through extraction, filtering, deduplication and tokenization.](_figures/pipeline.svg)

## Sizes

| Data set or model | Scale reported |
| --- | --- |
| [GPT-3](https://arxiv.org/abs/2005.14165) (2020) | about 300 billion training tokens |
| [LLaMA](https://arxiv.org/abs/2302.13971) (2023) | about 1.4 trillion tokens of data |
| [Llama 3](https://arxiv.org/abs/2407.21783) (2024) | over 15 trillion tokens |

Sources: web crawls (mostly [Common Crawl](https://commoncrawl.org)), books, scientific papers, code and reference works.

## A pipeline in miniature

```python
pages = [
    "<p>Water boils at 100 degrees Celsius at sea level.</p>",
    "<p>Water boils at 100 degrees Celsius at sea level.</p>",       # a copy
    "<nav>Home | Login | Cart</nav>",                                 # boilerplate
    "<p>BUY NOW!!! BEST PRICE!!! CLICK!!! CLICK!!!</p>",              # spam
    "<p>The derivative of x squared is 2x, by the power rule.</p>",
]
import re
stages = [("extract text", lambda d: [re.sub(r"<[^>]+>", "", p) for p in d]),
          ("length filter", lambda d: [t for t in d if len(t.split()) >= 6]),
          ("quality filter", lambda d: [t for t in d if t.count("!") / len(t.split()) < 0.3]),
          ("remove copies", lambda d: list(dict.fromkeys(d)))]
docs = pages
for name, step in stages:
    docs = step(docs)
    print(f"{name:15} {len(docs)} documents")
```

```output
extract text    5 documents
length filter   4 documents
quality filter  3 documents
remove copies   2 documents
```

Real filters are classifiers and rules, and each one is a judgement about what counts as good. An over-eager filter can remove whole dialects or topics ([Dodge and others, 2021](https://arxiv.org/abs/2104.08758)).

## Also decided here

Licences and opt-outs ([[Copyright and Training Data Provenance]]), removal of personal data, and keeping benchmark questions **out** of the training set ([[Benchmark Contamination and Leakage]]).

## Practise

<details><summary>Why publish a description of the data?</summary>
So others can judge bias, contamination and legal risk.
</details>

## Key terms

* **Corpus:** the collection of text used for training.
