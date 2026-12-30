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

Ten graded examples, to show the trade:

```python
labelled = [(0.92, True), (0.85, True), (0.74, True), (0.71, False), (0.63, True), (0.55, False),
            (0.48, True), (0.35, False), (0.22, False), (0.10, False)]      # grader score, truly relevant?
for upper in (0.5, 0.7, 0.9):
    used = [good for score, good in labelled if score >= upper]
    print(f"upper threshold {upper}: trusted {len(used)}, of which wrong {used.count(False)}, "
          f"good ones not trusted {sum(g for _, g in labelled) - used.count(True)}")
```

```output
upper threshold 0.5: trusted 6, of which wrong 2, good ones not trusted 1
upper threshold 0.7: trusted 4, of which wrong 1, good ones not trusted 2
upper threshold 0.9: trusted 1, of which wrong 0, good ones not trusted 4
```

No threshold is free. A low one trusts irrelevant passages; a high one sends good retrievals to the slower fallback. Decide which mistake costs more in your setting, then pick. Recheck when the grader or the documents change, since the scores will move.

## Not worth it when

Your collection is the only allowed source: then the right action for a bad retrieval is to **say you do not know**, not to fetch from the open web, which also brings untrusted text into the prompt.

## Practise

<details><summary>What is the risk of a web fallback for a company assistant?</summary>
Outdated or hostile pages answering questions about internal policy.
</details>

## Key terms

* **Retrieval evaluator:** a model that grades retrieved passages.
