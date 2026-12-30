If test questions were in the training data, a high score may be **memory** rather than ability.

**You need:** [[Benchmark Suites (MMLU, HELM, BIG-bench)]] and [[Data Deduplication and Quality Filtering]].

## Looking for overlap

```python
def ngrams(text, n=6):
    w = text.lower().replace("?", "").replace(".", "").split()
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}

corpus = "forum post: a train travels 120 km in 2 hours . what is its average speed ? answer 60 km per hour"
tests = ["A train travels 120 km in 2 hours. What is its average speed?",
         "In two hours a locomotive covers 120 kilometres. How fast is it going on average?"]
for q in tests:
    g = ngrams(q)
    print(f"{len(g & ngrams(corpus)) / len(g):4.0%} of 6-grams found: {q}")
```

```output
100% of 6-grams found: A train travels 120 km in 2 hours. What is its average speed?
  0% of 6-grams found: In two hours a locomotive covers 120 kilometres. How fast is it going on average?
```

The **paraphrase slips through**. Text matching finds only copies.

```bench
id: contamination-detection
title: Find the overlap
fallback: Edit a test item and see how much of it appears in the training text.
```

## Stronger checks

* Write **fresh** questions of the same style and compare: a drop suggests contamination. [Zhang and others (2024)](https://arxiv.org/abs/2405.00332) did this for grade-school maths and found several models scoring clearly lower on new problems.
* Use questions written after the model's training cut-off.
* Keep a private test set.

## Practise

<details><summary>Can a model developer be contaminated without intending it?</summary>
Yes: popular test questions are quoted all over the web.
</details>

## Key terms

* **Contamination:** test material present in training data.
