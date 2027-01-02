You have a year of records from the rule you run today. You have a new rule that you think is better. Trying it on real customers costs money and, if you are wrong, trust. Can the old records tell you how the new rule would have done? Sometimes, and only if the old one left some room for chance.

**You need:** [[Offline Reinforcement Learning]] and [[Rejection and Importance Sampling]].

## Re-weighting what happened

The records show what the **old** rule did, and what came of it. The new rule would have chosen differently. But for the cases where they agree, the recorded outcome is evidence about the new rule too, if you count it correctly.

The correction is the ratio of the two chances: how likely was this action under the new rule, divided by how likely under the old one ([[Rejection and Importance Sampling]]). An action the new rule loves but the old one rarely took counts for a lot; one it would never take counts for nothing.

```python
import numpy as np
rng = np.random.default_rng(0)
n, A = 20_000, 3
value = np.array([0.20, 0.50, 0.35])                              # the true payoff of each action

def evaluate(old, new):
    taken = rng.choice(A, n, p=old)
    paid = rng.random(n) < value[taken]
    weight = new[taken] / old[taken]
    estimate = (weight * paid).mean()
    effective = weight.sum() ** 2 / (weight ** 2).sum()            # how many records really count
    return estimate, effective

for name, old in (("old rule explores a little", np.array([0.2, 0.4, 0.4])),
                  ("old rule almost always picks action 0", np.array([0.94, 0.03, 0.03]))):
    new = np.array([0.0, 1.0, 0.0])                                # the new rule always picks action 1
    est, eff = evaluate(old, new)
    print(f"{name:40} estimate {est:.3f}  (truth {value[1]:.2f})   records that count: {eff:,.0f} of {n:,}")
```

```output
old rule explores a little               estimate 0.498  (truth 0.50)   records that count: 7,984 of 20,000
old rule almost always picks action 0    estimate 0.537  (truth 0.50)   records that count: 624 of 20,000
```

Both estimates are close to the truth. The difference is in the last column. When the old rule hardly ever tried action 1, the whole estimate rests on a few hundred records, and a different year would give a noticeably different answer.

## The question to ask first

**Did the old rule ever take this action, in this situation?** If not, nothing in the records can tell you what would have happened. No cleverness fixes it, and methods that appear to are extrapolating.

This is why it pays to make the rule you run today a little random, on purpose. A few percent of decisions taken at random cost a little now and make every future comparison possible. It is the same habit as in [[Uplift: Who Is Worth Persuading|uplift]] and in [[Learning to Rank]], and for the same reason.

## Three ways, and when to use them

| | How | Good | Bad |
| --- | --- | --- | --- |
| **Re-weighting** | count records by the ratio above | no model needed, unbiased | wild variance when the rules differ |
| **A learned model** | predict the outcome of any action, then ask it | steady | as wrong as the model is |
| **Both** | use the model, and correct it with the re-weighted residuals | usually the best of the two | more machinery |

The third is called **doubly robust**: it is right if *either* the model is right *or* the recorded chances are right ([Jiang and Li, 2015](https://arxiv.org/abs/1511.03722)). That is a good property when you are unsure of both.

## Over several steps it gets worse

For a single decision the ratio is one number. For a run of twenty decisions, the ratios **multiply**. Twenty factors, each a little above or below one, give a number that is nearly always tiny and occasionally enormous. The estimate then rests on one lucky record.

So long runs need a model of the world, or a way of cutting the chain, such as judging each step against a learned value. Honest methods report how many records effectively counted, and that figure is the one to look at before the estimate itself.

## Before you trust it

* **Was the old rule recorded honestly?** You need the chance of each action as it was at the time, not a reconstruction.
* **Has the world moved?** Records from last winter say little about this summer.
* **Did people overrule the rule?** Then the recorded chances are not the real ones.
* **Check the method on a change you already measured.** If it cannot reproduce the result of an experiment you ran, do not believe it about the next one.

## Practise

<details><summary>The new rule takes an action the old one never took. What does the estimate tell you?</summary>
Nothing about that action. The records contain no evidence, and any number the method returns comes from an assumption, not from data.
</details>

<details><summary>Why does adding a little randomness to today's rule make tomorrow cheaper?</summary>
It creates records for actions the rule would not normally take, and those are exactly the records a future comparison needs.
</details>

## Key terms

* **Off-policy evaluation:** estimating how a new rule would do, from records of an old one.
* **Importance weight:** the ratio of the new rule's chance of an action to the old one's.
* **Effective sample size:** how many records the estimate really rests on.
