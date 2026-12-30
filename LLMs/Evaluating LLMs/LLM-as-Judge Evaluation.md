Human grading is slow. A strong model can grade answers against a rubric, at scale, with **biases you must measure**.

**You need:** [[Benchmark Contamination and Leakage]] and [[Constitutional AI and RLAIF]].

## Why measure the judge

A judge is another model producing another output. Before its scores decide anything, treat it as a measuring instrument: find its systematic errors and see how often it agrees with people.

## Known biases

| Bias | The judge prefers |
| --- | --- |
| position | the answer shown first (or second) |
| length | longer answers |
| self | answers from its own family |
| style | confident, well-formatted text |

Studied in [MT-Bench](https://arxiv.org/abs/2306.05685) and [Wang and others (2023)](https://arxiv.org/abs/2305.17926).

## Ask twice, swapped

Simulate a judge that favours the first answer:

```python
import random
random.seed(0)

def judge(first, second, bias=0.3):
    return "first" if first - second + bias + random.gauss(0, 0.5) > 0 else "second"

def one_order(a, b):
    return "A" if judge(a, b) == "first" else "B"

def both_orders(a, b):
    x, y = judge(a, b), judge(b, a)
    if x == "first" and y == "second": return "A"
    if x == "second" and y == "first": return "B"
    return "tie"

for name, method in (("A always first", one_order), ("both orders", both_orders)):
    results = [method(0.5, 0.5) for _ in range(20_000)]      # the two answers are equally good
    print(f"{name:15}", {k: f"{results.count(k) / len(results):.0%}" for k in ("A", "B", "tie")})
```

```output
A always first  {'A': '73%', 'B': '27%', 'tie': '0%'}
both orders     {'A': '19%', 'B': '20%', 'tie': '61%'}
```

Swapping removes the advantage and turns order-driven verdicts into ties.

## Reading the figures

Asked once with A first, A wins 73% of the time. Asked in both orders, neither wins more often and most comparisons become ties, showing that the first result came from position rather than quality. Agreement of 85% sounds high; kappa of 0.70 is the share of agreement **beyond** what chance would give, which is what matters when one verdict is much more common than the others.

## Make it trustworthy

Give a specific rubric, ask for one criterion at a time, and **check agreement with human labels** on a sample before relying on it.

```python
human = [1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0]
model = [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0]
agree = sum(h == m for h, m in zip(human, model)) / len(human)
ph, pm = sum(human) / len(human), sum(model) / len(model)
chance = ph * pm + (1 - ph) * (1 - pm)
print(f"agreement {agree:.0%}, Cohen's kappa {(agree - chance) / (1 - chance):.2f}")
```

```output
agreement 85%, Cohen's kappa 0.70
```

## Practise

<details><summary>Why not report raw agreement alone?</summary>
Two graders who mostly say "pass" agree often by chance.
</details>

## Key terms

* **Rubric:** written criteria for grading.
