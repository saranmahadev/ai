Two questions about the **answer**: is it supported by the passages, and does it address what was asked?

**You need:** [[Grounded Generation and Faithfulness]].

$$\text{faithfulness} = \frac{\text{claims supported by the passages}}{\text{claims made}}$$

## Why two numbers

One asks about the answer and its **evidence**, the other about the answer and the **question**. Neither asks whether it is true. A single blended score would hide which one failed, and the fixes differ: unfaithful answers point at generation, irrelevant ones often at retrieval or at a misread question.

## They fail independently

```python
examples = [  # (answer, claims supported?, on topic?)
    ("24 days a year.",                            [True],        True),
    ("Laptops must be reported within 24 hours.",  [True],        False),
    ("30 days a year, and it never expires.",      [False, False], True),
]
for answer, claims, on_topic in examples:
    print(f"faithfulness {sum(claims) / len(claims):.1f}  relevant {'yes' if on_topic else 'no '}  | {answer}  (asked: how much leave?)")
```

```output
faithfulness 1.0  relevant yes  | 24 days a year.  (asked: how much leave?)
faithfulness 1.0  relevant no   | Laptops must be reported within 24 hours.  (asked: how much leave?)
faithfulness 0.0  relevant yes  | 30 days a year, and it never expires.  (asked: how much leave?)
```

The second is perfectly faithful and useless; the third is on topic and invented.

## Reading the three rows

The laptop sentence is fully supported and answers a different question. The "30 days" answer addresses the question and neither of its claims is supported. Splitting answers into claims matters for mixed cases: "24 days, which never expires" has one supported and one unsupported claim, scoring 0.5, where a whole-answer judgement would have to call it one or the other.

## Who judges the claims

A model splits the answer into claims and checks each ([[LLM-as-Judge Evaluation]]). The [RAGAS paper](https://arxiv.org/abs/2309.15217) defines such metrics. Check the judge against human labels before trusting its numbers, and remember an empty or evasive answer can score as faithful.

## Practise

<details><summary>What third thing would you measure?</summary>
Correctness against a reference answer, where one exists; and whether it declines when it should.
</details>

## Key terms

* **Claim:** one checkable statement in an answer.
