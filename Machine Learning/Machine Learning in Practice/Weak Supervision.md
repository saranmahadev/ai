Hand-labelling 100,000 messages takes months. Writing down five rough rules takes an afternoon. **Weak supervision** lets many cheap, unreliable rules label the data together, after working out **how unreliable each one is**.

**You need:** [[Labelling Data]] and [[Independence]].

## Rules that are wrong, but not always

To find complaints among customer messages, an expert might offer:

* it contains "refund" → complaint;
* it has three exclamation marks → complaint;
* it was sent at night → complaint (a little more often than not);
* it starts with "thank" → not a complaint.

None is good enough to be *the* label. Each may also say "no opinion" when it does not apply. Such a rule is called a **labelling function**. It can be a keyword, an old model, a database look-up, or a question put to a language model.

## Voting wastes the good ones

Simulate five rules. One is right 90% of the time, and the others are little better than a coin.

```python
import numpy as np
r = np.random.default_rng(0)
truth = r.choice([-1, 1], 5000)
skill = np.array([0.90, 0.60, 0.58, 0.55, 0.60])                          # unknown to us
votes = np.where(r.random((5000, 5)) < skill, truth[:, None], -truth[:, None])

print(f"majority vote:  {np.mean(np.sign(votes.sum(1)) == truth):.1%} right")
```

```output
majority vote:  76.7% right
```

The majority is **worse** than the best rule alone. Four poor rules outvote one good one.

If we knew each rule's skill, we could weight the votes. But knowing it seems to need true labels, which is what we lack.

## Skill without answers

Here is the surprising part. You can find out how good each rule is **only from how they agree with each other**.

Think of three people answering a quiz whose answers you do not have. If two of them agree far more often than chance, and their errors are unrelated, it can only be because both are often right. Each pair's agreement is the product of two skills. With three pairs you have three equations and three unknowns, and you can solve them.

```python
agree = votes.T @ votes / len(votes)                                       # +1 always agree, 0 like coins
strength = np.zeros(5)
for i in range(5):
    others = [j for j in range(5) if j != i]
    strength[i] = np.median([np.sqrt(abs(agree[i, j] * agree[i, k] / agree[j, k])) for j in others for k in others if j < k])
estimated = (1 + strength) / 2
print("estimated skill:", estimated.round(2))
print("actual skill:   ", skill)

weights = np.log(estimated / (1 - estimated))                              # the right weight for independent votes
print(f"weighted vote:  {np.mean(np.sign(votes @ weights) == truth):.1%} right")
```

```output
estimated skill: [0.89 0.61 0.57 0.54 0.6 ]
actual skill:    [0.9  0.6  0.58 0.55 0.6 ]
weighted vote:  90.3% right
```

Not one true label was used, and the skills came out within a couple of points. With the right weights, the good rule is believed and the others only break ties.

Then train an ordinary model on the resulting labels. It can learn from the **words** of a message, so it also handles messages to which no rule applied. That step is the point of the exercise: rules cover part of the data, and the model carries the pattern to the rest.

The approach was developed in the Snorkel project ([Ratner and others, 2017](https://arxiv.org/abs/1711.10160)).

## The assumption to watch

The trick rests on errors being **unrelated**. Write three rules that are really one rule ("refund", "refunds", "refunded") and they agree all the time. The method concludes that they are excellent, and your one weak idea wins every vote.

So write rules that look at different things: one at the words, one at the time, one at the customer's history.

## Keep a small honest set

Label two or three hundred items by hand and never use them for writing rules. They tell you whether any of this is working. Without them, weak supervision is a machine for producing confident mistakes in bulk.

## When to use it

* **Good fit:** experts can say *why* something belongs to a class, data is plentiful, and the definition may change. When it does, you edit a rule and relabel everything in minutes.
* **Poor fit:** nobody can put the reason into words (is this face smiling?), or you need only a thousand labels. Then just label them.

## Practise

<details><summary>Two rules agree on 99% of items. Does that prove they are both accurate?</summary>
No. They may share the same source of error, such as the same keyword. The argument needs independent errors.
</details>

<details><summary>Why train a model on the combined labels, when the rules already label the data?</summary>
The rules are silent on many items and rigid on the rest. The model learns from all the features and generalises beyond what the rules mention.
</details>

## Key terms

* **Labelling function:** a cheap rule that votes for a label or abstains.
* **Weak supervision:** training on labels combined from several imperfect sources.
