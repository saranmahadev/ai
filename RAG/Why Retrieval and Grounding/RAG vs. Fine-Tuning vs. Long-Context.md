Three ways to make a model work with your information: **retrieve** it, **train** on it, or **paste** all of it into the prompt.

**You need:** [[Parametric vs. Non-Parametric Knowledge]], [[Long-Context Transformers]] and [[Fine-Tuning for a Specific Task]].

## Cost per question

```python
price_in = 3.0 / 1e6                          # dollars per input token, illustrative
cached = 0.3 / 1e6
corpus = 500_000                              # tokens of documents
retrieved, question, answer_cost = 3_000, 100, 0.006
for name, dollars in (("paste everything", (corpus + question) * price_in),
                      ("paste, cached prefix", corpus * cached + question * price_in),
                      ("retrieve 3,000 tokens", (retrieved + question) * price_in)):
    total = dollars + answer_cost
    print(f"{name:22} ${total:.4f} per question   ${total * 100_000:9,.0f} per 100,000")
```

```output
paste everything       $1.5063 per question   $  150,630 per 100,000
paste, cached prefix   $0.1563 per question   $   15,630 per 100,000
retrieve 3,000 tokens  $0.0153 per question   $    1,530 per 100,000
```

Retrieval also has to be built and maintained, and embedding and searching cost something (usually far less than the model call).

## Choose

| Situation | Usually |
| --- | --- |
| small, stable set of documents; few questions | paste it in |
| large or changing documents; need sources or access rules | retrieval |
| a behaviour, format or style | fine-tuning |
| whole-document tasks (summarise all of it) | long context |

They combine: retrieve whole sections into a long context, or fine-tune a model to use retrieved text well.

```python
def choose(tokens, changes_often, needs_sources, is_behaviour):
    if is_behaviour:
        return "fine-tune (or first try a better prompt)"
    if tokens < 100_000 and not changes_often and not needs_sources:
        return "long context"
    return "retrieval"

print(choose(40_000, False, False, False))
print(choose(5_000_000, True, True, False))
print(choose(0, False, False, True))
```

```output
long context
retrieval
fine-tune (or first try a better prompt)
```

These limits are rules of thumb; test both on your questions.

## Practise

<details><summary>Why is fine-tuning a poor way to add weekly facts?</summary>
Retraining is slow, and the model may still recall them wrongly and cannot cite them.
</details>

## Key terms

* **Long-context approach:** supplying all the material in the prompt.
