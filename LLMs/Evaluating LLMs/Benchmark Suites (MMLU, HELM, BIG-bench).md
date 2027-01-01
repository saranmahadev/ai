A **benchmark** is a fixed set of tasks and a scoring rule, so that different models can be compared.

**You need:** [[Test-Time Compute Scaling]].

*Last reviewed January 2027.*

## What a benchmark is for

It makes comparison repeatable: everyone answers the same questions under the same rule. What it cannot tell you is how a model will do on work unlike those questions.

## The well-known ones

| Benchmark | What it asks |
| --- | --- |
| [MMLU](https://arxiv.org/abs/2009.03300) | multiple-choice questions in 57 subjects |
| [BIG-bench](https://arxiv.org/abs/2206.04615) | over 200 tasks contributed by many authors |
| [HELM](https://arxiv.org/abs/2211.09110) | many scenarios, measuring accuracy, robustness, fairness and more |
| [GPQA](https://arxiv.org/abs/2311.12022) | graduate-level science questions hard to search for |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | fix real issues in code repositories, checked by tests |

Older ones **saturate**: when top models all score near the ceiling, the test no longer separates them. MMLU got there first, with scores above 90%. Others wear out in different ways: in February 2026 OpenAI [stopped reporting](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) a popular version of SWE-bench, because many of its tests were faulty and its answers had leaked into training data. Newer tests try other routes: [[ARC-AGI]] asks for rules nobody has seen, and [[Humanity's Last Exam]] for expert knowledge.

## An average hides things

```python
scores = {"A": {"law": 0.71, "maths": 0.92, "medicine": 0.70}, "B": {"law": 0.80, "maths": 0.71, "medicine": 0.82}}
for model, by_subject in scores.items():
    print(model, f"average {sum(by_subject.values()) / 3:.3f}", by_subject)
```

```output
A average 0.777 {'law': 0.71, 'maths': 0.92, 'medicine': 0.7}
B average 0.777 {'law': 0.8, 'maths': 0.71, 'medicine': 0.82}
```

Equal averages, different models. Read the part that matches your use.

```bench
id: benchmark-category-breakdown
title: Behind the average
fallback: Compare two models by category and by overall score.
```

## Reading the two models

A and B both average 0.777. A is strong in maths and weaker in medicine; B is the reverse. For a medical assistant, B is clearly better, and the headline number says they are the same. Always open the per-subject table.

## Details that move a score

Prompt wording, number of examples in the prompt, sampling settings, how an answer is extracted. Compare numbers only when these match.

## Practise

<details><summary>What does a multiple-choice test not measure?</summary>
Writing, following long instructions, asking for clarification, and knowing when not to answer.
</details>

## Key terms

* **Saturation:** scores too high to tell models apart.
