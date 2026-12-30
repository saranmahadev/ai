If retrieval returns poor passages, generating from them produces confident nonsense. **Corrective RAG** grades them first and takes another route when needed.

**You need:** [[Self-RAG and Reflective Retrieval]].

## The problem it targets

A retriever returns its nearest passages whether or not any is relevant. A model given irrelevant text often answers from it anyway, or blends it with guesses. Grading the passages first turns "always answer" into a choice.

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

## Reading the three cases

The best score decides the route: 0.91 is clearly usable, 0.12 clearly not, 0.55 uncertain. Raising the upper threshold sends more cases to the slower fallback; lowering the lower one lets more junk through. The scores must come from something that judges **relevance**, such as a cross-encoder, and they mean different things for different graders, so numbers cannot be copied between systems.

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
