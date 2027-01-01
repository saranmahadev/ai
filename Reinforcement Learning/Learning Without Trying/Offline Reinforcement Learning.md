A hospital has ten years of records: what state patients were in, what was given, how it ended. Nobody may experiment on them. Can a machine learn a better treatment policy from the records **alone**? Sometimes, if it is modest about what it does not know.

**You need:** [[Deep Q-Networks]] and [[The Trouble with Max]].

## Why not just run Q-learning on it?

Q-learning is off-policy, so in principle it can learn from anybody's data. In practice it goes wrong in a typical way. It looks for the best action, and among the best-*looking* are always some that were hardly ever tried, whose estimate is too high by luck.

When an agent can act, that heals itself: it tries the action, is disappointed, and corrects. Offline it never finds out. It keeps its illusion, and builds on it.

Here are 20 possible treatments. Some were used a hundred times, some once.

```python
import numpy as np
r = np.random.default_rng(0)
rows = []
for _ in range(3000):                                                # 3,000 imaginary hospitals
    true = r.uniform(0, 1, 20)                                       # how good each treatment really is
    used = r.choice([1, 3, 10, 100], 20)                             # how often it was recorded
    seen = true + r.normal(0, 1, 20) / np.sqrt(used)                 # its average in the records
    best_looking = seen.argmax()
    cautious = (seen - 1.5 / np.sqrt(used)).argmax()                 # subtract something for lack of evidence
    usual = used.argmax()
    rows.append([seen[best_looking], true[best_looking], used[best_looking] == 1, true[cautious], true[usual], true.max()])
m = np.mean(rows, axis=0)
print(f"best-looking treatment: promises {m[0]:.2f}, delivers {m[1]:.2f}; in {m[2]:.0%} of hospitals it was tried once")
print(f"cautious choice:        delivers {m[3]:.2f}")
print(f"most common treatment:  delivers {m[4]:.2f}")
print(f"(the best possible:     {m[5]:.2f})")
```

```output
best-looking treatment: promises 1.85, delivers 0.67; in 63% of hospitals it was tried once
cautious choice:        delivers 0.79
most common treatment:  delivers 0.51
(the best possible:     0.95)
```

The best-looking treatment promises 1.85, when nothing can be above 1. In most cases it had been used on a single patient.

The cautious rule lowers each estimate according to how **little** is known. What it chooses is well supported, and turns out better than the gamble and much better than common practice. Compare with [[Exploring on Purpose]], where little knowledge earned a *bonus*. There you could try and find out. Here you cannot, so the sign is turned round.

## Three ways of being modest

* **Stay near the data.** Allow only actions that people really took in similar situations.
* **Mark down the unknown.** [Conservative Q-learning](https://arxiv.org/abs/2006.04779) (2020) trains the network to give low values to actions that are not in the records.
* **Never ask about actions not taken.** [Implicit Q-learning](https://arxiv.org/abs/2110.06169) (2021) learns only from actions in the data, and aims at the better ones among them.

All have a dial between "imitate" and "improve". If the records cover little, turn it towards imitation.

## The records have gaps of another kind

Doctors do not choose at random. They give the strongest medicine to the **sickest** patients, who then die more often. In the records that medicine looks harmful.

If the reason for the choice (how ill the patient looked) is not recorded, no algorithm can repair this. It is [[Correlation vs Causation|confounding]], and it is the first question to ask of any such project: *do the records contain everything the decision was based on?*

## How do you know that it works?

You may not simply try it. To estimate from old data how a **new** policy would have done is a hard problem in itself. One can look only at the cases in which the old decision happened to agree with the new policy, and weigh them by how unusual that was. With long sequences of decisions, hardly any case agrees all the way through, and the estimate becomes very unsure.

So in practice: compare several estimates; show experts where the policy **disagrees** with them, and let them judge those cases; then a small, supervised trial. [Levine and others](https://arxiv.org/abs/2005.01643) (2020) give a thorough and sober overview.

## When it is the right tool

* Plenty of records, in which **different** things were tried in similar situations.
* Experiments are dangerous, dear or slow.
* The results are recorded, and so are the grounds for the decisions.

If everyone always did the same, there is nothing to compare. Then you can imitate and no more.

A common middle way is to start from the records and then refine with a little careful experience. Watch the switch: the too-high values appear just at the moment when the policy is let loose.

## Practise

<details><summary>In the records, a drug given once cured the patient. Should the policy prefer it?</summary>
No. One case says almost nothing. A cautious policy marks it down for lack of evidence.
</details>

<details><summary>Why is a bonus for the unknown right online and wrong offline?</summary>
Online, trying the unknown brings knowledge and corrects errors. Offline, nothing is tried, so an error is never found out.
</details>

## Key terms

* **Offline reinforcement learning:** learning a policy from recorded data alone.
* **Pessimism:** lowering estimates where there is little evidence.
* **Confounding:** a hidden reason that influenced both the decision and the result.
