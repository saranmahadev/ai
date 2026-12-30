If retrieval returns poor passages, generating from them produces confident nonsense. **Corrective RAG** grades them first and takes another route when needed.

**You need:** [[Self-RAG and Reflective Retrieval]].

## Three outcomes

```python
def route(scores, correct=0.7, wrong=0.3):
    best = max(scores, default=0)
    if best >= correct:
        return "correct: use the good passages"
    if best < wrong:
        return "incorrect: search elsewhere"
    return "ambiguous: combine both"

for scores in ([0.91, 0.4], [0.12, 0.05], [0.55, 0.2]):
    print(scores, "→", route(scores))
```

```output
[0.91, 0.4] → correct: use the good passages
[0.12, 0.05] → incorrect: search elsewhere
[0.55, 0.2] → ambiguous: combine both
```

[CRAG (Yan and others, 2024)](https://arxiv.org/abs/2401.15884) trains a small retrieval evaluator, falls back to web search, and strips irrelevant sentences from kept passages.

## Choose the thresholds from data

Label some retrievals good or bad, and see what each threshold lets through ([[Thresholds, Costs and Trade-offs]]).

## Not worth it when

Your collection is the only allowed source: then the right action for a bad retrieval is to **say you do not know**, not to fetch from the open web, which also brings untrusted text into the prompt.

## Practise

<details><summary>What is the risk of a web fallback for a company assistant?</summary>
Outdated or hostile pages answering questions about internal policy.
</details>

## Key terms

* **Retrieval evaluator:** a model that grades retrieved passages.
