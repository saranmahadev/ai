A company sends a discount to the customers who are most likely to leave. Afterwards, more of them leave than before. The model was accurate. It answered the wrong question: who **will** leave, and not whom a letter would **keep**.

**You need:** [[Causal Inference Basics]] and [[Logistic Regression as a Classifier]].

## Four kinds of people

| | With a letter | Without | |
| --- | --- | --- | --- |
| **Sure things** | stay | stay | the letter is wasted |
| **Lost causes** | leave | leave | the letter is wasted |
| **Persuadables** | stay | leave | the only ones worth it |
| **Sleeping dogs** | leave | stay | the letter reminds them that they can cancel |

A model of who leaves mixes lost causes with persuadables. And it puts the sleeping dogs nowhere.

What you want is the **difference** the letter makes to each person. It is called the **uplift**.

## You can never see it

For one person, you see what happened with the letter, or without. Never both. So you can't look up the answer and train on it.

For **groups**, you can. Send the letter to half of the customers, chosen **at random**. Then, for people of a certain kind, compare those who got it with those who didn't ([[Causal Inference Basics]]).

The simplest method takes this literally. Train one model on those who got the letter and another on those who didn't. For each person, take the difference of the two predictions.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
rng = np.random.default_rng(0)
n = 40_000
trouble, bored = rng.random(n), rng.random(n)                    # complaints lately, little use lately
sent = rng.random(n) < 0.5                                       # by the toss of a coin
leave = 0.1 + 0.6 * trouble                                      # angry customers leave, letter or not
effect = np.where(bored > 0.5, -0.25 * (1 - trouble), 0.10 * (1 - trouble))   # the bored can be won back, others are woken up
left = rng.random(n) < np.clip(leave + 0.15 * bored + sent * effect, 0, 1)
X = np.column_stack([trouble, bored]); train, test = slice(0, 30_000), slice(30_000, n)

fit = lambda mask: RandomForestClassifier(100, min_samples_leaf=100, random_state=0, n_jobs=1).fit(X[train][mask], left[train][mask])
chance = lambda m: m.predict_proba(X[test])[:, 1]
with_letter, without = fit(sent[train]), fit(~sent[train])
risk, uplift = chance(without), chance(without) - chance(with_letter)     # uplift: customers saved

def saved(score, share=0.3):
    """Customers saved per 100 letters among those ranked highest, measured by the coin toss."""
    top = np.argsort(-score)[:int(share * len(score))]
    s, l = sent[test][top], left[test][top]
    return 100 * (l[~s].mean() - l[s].mean())
print(f"letters to anyone:           {saved(rng.random(10_000)):5.1f} saved per 100 letters")
print(f"to those likeliest to leave: {saved(risk):5.1f}")
print(f"to those with most uplift:   {saved(uplift):5.1f}")
```

```output
letters to anyone:             3.8 saved per 100 letters
to those likeliest to leave:   1.3
to those with most uplift:    17.8
```

The accurate model of who leaves did **worse** than sending letters to anyone. It chose the angry ones, whom no letter would keep.

## How can you score it, if you never see the answer?

As in the code. Rank people by the predicted uplift, and take the top 30%. Among **them**, some got a letter and some didn't, by the toss of a coin. The difference between these two is the real effect in the group. Do this for the top 10%, 20% and so on, and you can see where it stops being worth the stamp.

## Why it's hard

* **The signal is small.** Letters change a few people in a hundred. You need tens of thousands of cases, where a model of leaving needs thousands.
* **Two errors add up.** Each model is a bit wrong, and the difference of two nearly equal numbers is mostly error. Newer methods predict the difference directly.
* **Without a coin toss, be careful.** If staff chose whom to write to, the groups differ from the start. You can try to correct for that, and you'll never be sure.

## Where else to ask this way

Whom does a medicine help, which pupils gain from extra lessons, who needs a reminder? Whenever an action costs something, "who is at risk?" is the easy question, and "whom can we help?" the right one.

## Practise

<details><summary>A model finds people who buy with probability 0.95, and sends them vouchers. Sales in the group are superb. Is the campaign a success?</summary>
Probably not. They would have bought anyway, and now they pay less. Compare with similar people who got no voucher.
</details>

<details><summary>Why must the letters be sent at random at first?</summary>
Only then is the group without letters a fair picture of what would have happened to the others.
</details>

## Key terms

* **Uplift:** the difference an action makes to one person's chance of an outcome.
* **Persuadable:** someone whose outcome changes for the better because of the action.
* **Two-model approach:** predicting with and without the action, and subtracting.
