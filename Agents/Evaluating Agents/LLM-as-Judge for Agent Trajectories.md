A model reads a whole run and scores it, for the things code cannot check.

**You need:** [[Trajectory-Level Evaluation]].

## Calibrate before trusting

```python
human = [1, 1, 0, 0, 1, 0, 1, 1, 0, 1]
judge = [1, 1, 0, 1, 1, 1, 1, 1, 0, 1]
agree = sum(h == j for h, j in zip(human, judge)) / len(human)
false_pass = sum(j and not h for h, j in zip(human, judge))
base = sum(human) / len(human)
judged = sum(judge) / len(judge)
print(f"agreement {agree:.0%}, false passes {false_pass}, humans {base:.0%} success, judge says {judged:.0%}")
```

```output
agreement 80%, false passes 2, humans 60% success, judge says 80%
```

Agreement looks fine while the judge **overstates success**: its errors all go one way.

## Make it better

A specific rubric with one question at a time; give the judge the **evidence** (tool results, final state), not only the agent's account; swap the order when comparing two runs ([[LLM-as-Judge Evaluation]]).

## Practise

<details><summary>Can an agent's output influence its judge?</summary>
Yes. Text in the trajectory can persuade or instruct it, so treat it as data.
</details>

## Key terms

* **Calibration:** comparing a judge with trusted labels.
