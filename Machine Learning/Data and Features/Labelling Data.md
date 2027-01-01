A model cannot be more right than its labels. Somebody has to say which emails are spam and which scans show a tumour, and how that is organised often matters more than the choice of model.

**You need:** [[Datasets, Features and Labels]] and [[Missing Values and Cleaning]].

## Do people even agree?

Before paying for ten thousand labels, have two people label the same hundred, separately. If they disagree on a fifth, no model will settle the matter, because there is no agreed answer to learn.

Simple agreement misleads, though. Suppose 93% of messages are harmless. Two people who label without reading, mostly pressing "harmless", will agree most of the time. **Cohen's kappa** subtracts the agreement that chance alone would bring:

$$\kappa = \frac{\text{observed agreement} - \text{agreement by chance}}{1 - \text{agreement by chance}}$$

```python
def kappa(a, b):
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    chance = sum((a.count(c) / n) * (b.count(c) / n) for c in set(a + b))
    return observed, chance, (observed - chance) / (1 - chance)

rare_a = ["ok"] * 90 + ["bad"] * 4 + ["bad"] * 3 + ["ok"] * 3             # 1 item in 14 is bad
rare_b = ["ok"] * 90 + ["bad"] * 4 + ["ok"] * 3 + ["bad"] * 3
even_a = ["ok"] * 47 + ["bad"] * 47 + ["bad"] * 3 + ["ok"] * 3             # half are bad
even_b = ["ok"] * 47 + ["bad"] * 47 + ["ok"] * 3 + ["bad"] * 3
for name, a, b in (("rare problem", rare_a, rare_b), ("even split", even_a, even_b)):
    o, c, k = kappa(a, b)
    print(f"{name:12} agree {o:.0%}   by chance {c:.0%}   kappa {k:.2f}")
```

```output
rare problem agree 94%   by chance 87%   kappa 0.54
even split   agree 94%   by chance 50%   kappa 0.88
```

Both pairs agree on 94 of 100. For the even split that is excellent. For the rare problem it is poor, and a closer look shows why: of the ten messages that **either** person called bad, they agreed on only four. The thing you care about is the thing they cannot agree on.

There is no magic value of kappa. Below about 0.6, look at the disagreements before going on.

## Fix the guide, not the people

Disagreement usually means the **instructions** are unclear. Is "this phone is sick!" positive? Is a parked car with a person in it "a parked car"? Take the cases people disagreed on, decide them, and write the decisions down with examples. Then test again on a fresh hundred. Two or three rounds of this are worth more than thousands of extra labels.

A good guide has a definition for each label, the hard cases with their answers, and a way to say **"I can't tell"**. Without that last one, people guess, and the guesses look exactly like knowledge.

## How many people per item?

If people are independently right 80% of the time, three of them voting are right 90% of the time. But that triples the cost, and their errors are rarely independent: everyone misreads the same sarcastic tweet.

A common arrangement: one person per item, two for a random tenth to keep measuring agreement, and an expert for the disagreements.

## Labels that lie

* **The easy substitute.** You want "the patient was ill" and you have "the patient was billed for treatment". The model learns billing. A widely used hospital system learned cost instead of need in this way, and under-served Black patients ([Obermeyer and others, 2019](https://doi.org/10.1126/science.aax2342)).
* **Showing the model's answer first.** It is faster, and people tend to accept what they see, so the model ends up marking its own homework. Hide it for a sample, to measure the effect.
* **Tired people.** Quality falls through the day. Mix in items whose answer you know, and watch the score.
* **Old labels.** The guide changed in March. Labels from before mean something else. Store the date, the person and the version of the guide with each one.

## Look after the labellers

Labelling violent or abusive material harms the people who do it. Limit the hours, blur by default, offer support, and pay decently. It is also in your interest, since exhausted people label badly.

## Practise

<details><summary>Two labellers agree on 98% of transactions, and 1% are fraud. Should you be pleased?</summary>
Not yet. Near 98% is what chance alone gives when almost everything is "not fraud". Look at kappa, and at the fraud cases themselves.
</details>

<details><summary>You have money for 1,000 labels. Why spend 200 of them on items labelled twice?</summary>
To learn how reliable labels are and where the guide is unclear. Without that, you cannot tell a model's errors from the labels' errors.
</details>

## Key terms

* **Annotation guide:** the written rules for labelling, with examples of hard cases.
* **Cohen's kappa:** agreement between two people beyond what chance would give.
