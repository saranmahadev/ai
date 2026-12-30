A model reads a whole run and scores it, for the things code cannot check.

**You need:** [[Trajectory-Level Evaluation]].

## When code cannot judge

Was the reply polite? Did the summary mislead? Was the chosen approach reasonable? These resist rules. A model can read thousands of runs, far more than people can, provided you know how much to trust it.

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

## Reading the calibration

The judge agrees with people on 8 of 10 runs, yet both disagreements are passes that humans failed. It reports 80% success where the truth is 60%. Agreement alone would not have shown this: always look at false passes and false failures **separately**.

Calibrate on enough examples, including hard ones, and repeat when you change the judge's model or prompt. Where code can check something, use code and leave the judge the rest.

## Make it better

A specific rubric with one question at a time; give the judge the **evidence** (tool results, final state), not only the agent's account; swap the order when comparing two runs ([[LLM-as-Judge Evaluation]]).

## Practise

<details><summary>Can an agent's output influence its judge?</summary>
Yes. Text in the trajectory can persuade or instruct it, so treat it as data.
</details>

## Key terms

* **Calibration:** comparing a judge with trusted labels.
