"It succeeds 70% of the time" sounds like a complete answer. It hides **which** tasks fail, **whether the same task works twice**, and **how bad** the failures are.

**You need:** [[Agent Benchmarks and Task Suites]].

## Two agents, both 70%

Each agent gets ten tasks, and tries every task ten times. Agent A can do seven of the tasks and cannot do three. Agent B has a 70% chance at anything.

```python
import random
rng = random.Random(4)
chance = {"A": [1.0] * 7 + [0.0] * 3, "B": [0.7] * 10}

for name, tasks in chance.items():
    wins = [sum(rng.random() < p for _ in range(10)) for p in tasks]
    print(f"{name}: wins out of 10, per task {wins}")
    print(f"   average {sum(wins) / 100:.0%}   tasks that worked every time: {sum(w == 10 for w in wins)} of 10")
```

```output
A: wins out of 10, per task [10, 10, 10, 10, 10, 10, 10, 0, 0, 0]
   average 70%   tasks that worked every time: 7 of 10
B: wins out of 10, per task [9, 7, 8, 7, 4, 7, 5, 7, 5, 7]
   average 66%   tasks that worked every time: 0 of 10
```

The averages are close. Living with the two is not. You can deploy A today for the seven tasks it does and send the rest to a person. B gives you no task you can rely on. A single attempt per task cannot tell them apart: **repeat each task**, and report the results per task.

## Once, or every time?

Two numbers describe repeated attempts:

* **pass@k**: at least one of k attempts succeeds.
* **pass^k**: all k attempts succeed.

If each attempt succeeds independently with probability p, pass@k is 1 − (1 − p)ᵏ and pass^k is pᵏ.

```python
for p in (0.9, 0.7):
    for k in (1, 4, 8):
        print(f"per try {p:.0%}, k={k}: pass@{k} {1 - (1 - p) ** k:6.1%}   pass^{k} {p ** k:6.1%}")
```

```output
per try 90%, k=1: pass@1  90.0%   pass^1  90.0%
per try 90%, k=4: pass@4 100.0%   pass^4  65.6%
per try 90%, k=8: pass@8 100.0%   pass^8  43.0%
per try 70%, k=1: pass@1  70.0%   pass^1  70.0%
per try 70%, k=4: pass@4  99.2%   pass^4  24.0%
per try 70%, k=8: pass@8 100.0%   pass^8   5.8%
```

They move in opposite directions. An agent that is right 90% of the time looks perfect by pass@8 and fails more than half the time by pass^8.

Use the one that matches the job. If you can **recognise** a good result, as with code that has tests, take many attempts and keep the best: pass@k. If each attempt acts on the world, as when issuing refunds, customers meet pass^k. The authors of [τ-bench](https://arxiv.org/abs/2406.12045) (2024) introduced pass^k for this reason; in their retail setting the best agent they tested fell below 25% at k = 8.

## Not all failures are equal

"I could not find that order" and "I deleted the wrong order" both score zero. Report severity next to the rate:

| | Agent C | Agent D |
| --- | --- | --- |
| Success | 90% | 86% |
| Stopped and asked for help | 2% | 13% |
| Did harm | 8% | 1% |

D has the lower success rate and is the one to deploy. An agent that knows when to stop is worth more than four points of success.

## How sure is the number?

Seven passes out of ten could easily come from an agent whose true rate is anywhere from about 40% to 90%. Say how many attempts are behind a rate, and do not rank two agents on a handful ([[How Much to Trust a Test Score]]).

## Practise

<details><summary>Which matters for an agent that issues refunds, pass@k or pass^k?</summary>
pass^k. Every attempt has a real effect, so you cannot try eight times and keep the best.
</details>

<details><summary>An agent passes 95% of attempts. Roughly how often does it get ten in a row?</summary>
0.95¹⁰ ≈ 60%.
</details>

## Key terms

* **pass@k:** the chance that at least one of k attempts succeeds.
* **pass^k:** the chance that all k attempts succeed.
