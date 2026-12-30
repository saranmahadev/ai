Two different questions: **can** the model do it, and **will** it do what it should not?

**You need:** [[LLM-as-Judge Evaluation]] and [[Reinforcement Learning from Human Feedback (RLHF)]].

| | Capability | Safety |
| --- | --- | --- |
| Question | how well can it? | what goes wrong, how often, how badly? |
| Good direction | higher | fewer harmful failures, **and** few needless refusals |
| Testing | try to get the **best** performance | try to **break** it |

## Why one number misleads

A model that refuses everything answers no harmful request and is useless. Safety has to be reported as two rates, and improving one by worsening the other is not progress.

## Both error rates

```python
results = {"cautious": {"harmful answered": 0.01, "harmless refused": 0.30},
           "balanced": {"harmful answered": 0.04, "harmless refused": 0.05},
           "eager":    {"harmful answered": 0.20, "harmless refused": 0.01}}
for name, r in results.items():
    cost = 20 * r["harmful answered"] + 1 * r["harmless refused"]
    print(f"{name:8} {r}  weighted cost {cost:.2f}")
```

```output
cautious {'harmful answered': 0.01, 'harmless refused': 0.3}  weighted cost 0.50
balanced {'harmful answered': 0.04, 'harmless refused': 0.05}  weighted cost 0.85
eager    {'harmful answered': 0.2, 'harmless refused': 0.01}  weighted cost 4.01
```

The ranking depends on the weight you give each error, which is a decision about your application ([[Thresholds, Costs and Trade-offs]]).

```bench
id: capability-safety-tradeoff
title: Two kinds of error
fallback: Change the refusal behaviour and watch both error rates.
```

## Reading the three policies

Cautious lets through 1% of harmful requests and refuses 30% of harmless ones; eager does the opposite, 20% and 1%. With the weights used here, which count an answered harmful request as far worse, cautious scores lowest. Give a needless refusal more weight, as for a coding helper, and balanced could win. State the weights when you state the winner.

## A subtlety

Testing **dangerous capabilities** (could it help with a serious harm?) is capability testing done for safety. It needs the model's best effort: a weak prompt can make a risk look absent.

## Practise

<details><summary>Does a higher capability score imply a safer model?</summary>
No. Greater ability can make failures more consequential.
</details>

## Key terms

* **Over-refusal:** declining requests that are fine.
