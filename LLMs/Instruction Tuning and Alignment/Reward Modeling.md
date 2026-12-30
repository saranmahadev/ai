People find it easier to say **which of two** answers is better than to write the ideal one. A **reward model** learns to score answers from such choices.

**You need:** [[Instruction Dataset Construction]] and [[Human Evaluation of Generated Content]].

## Why comparisons

Ask two people to score an answer from 1 to 10 and their scales differ. Ask which of two is better and they agree far more often. The model below turns many such choices back into a single score per answer.

## Bradley–Terry

The probability that answer a is preferred to b:

$$P(a \succ b) = \sigma\big(r(a) - r(b)\big)$$

Train r to make the observed choices likely.

## Learn a hidden preference

Answers have three features; raters mostly care about correctness, and a little about length:

```python
import numpy as np
rng = np.random.default_rng(0)
names = ["correct", "polite", "length"]
true_weights = np.array([3.0, 1.0, 0.8])

a, b = rng.random((2, 2000, 3))
chose_a = rng.random(2000) < 1 / (1 + np.exp(-((a - b) @ true_weights)))

w = np.zeros(3)
for step in range(3000):
    p = 1 / (1 + np.exp(-((a - b) @ w)))
    w += 1.0 * (a - b).T @ (chose_a - p) / 2000
print("learned weights:", {n: round(float(v), 2) for n, v in zip(names, w)})
```

```output
learned weights: {'correct': 3.2, 'polite': 1.13, 'length': 0.74}
```

It recovers what the raters reward, **including the taste for length** whether or not you wanted it.

```bench
id: reward-model-bradley-terry
title: Learn from choices
fallback: Record preferences between answers and watch the scores adjust.
```

## Reading the weights

The learned weights come out ordered like the raters' tastes: correctness first, then politeness, then length. Length was a minor preference, but it is in the reward now, and anything that optimises this score can gain by being longer. Where raters disagree with one another, the model learns the average, which may match none of them.

## One comparison, followed

```python
a = np.array([1.0, 0.2, 0.9])          # correct, polite, long
b = np.array([0.0, 0.9, 0.3])          # wrong, polite, short
w = np.zeros(3)
for turn in range(3):                   # the rater chose a, three times over
    p = 1 / (1 + np.exp(-((a - b) @ w)))
    print(f"model's probability that a wins: {p:.3f}   weights {np.round(w, 2).tolist()}")
    w += 1.0 * (1 - p) * (a - b)
```

```output
model's probability that a wins: 0.500   weights [0.0, 0.0, 0.0]
model's probability that a wins: 0.716   weights [0.5, -0.35, 0.3]
model's probability that a wins: 0.810   weights [0.78, -0.55, 0.47]
```

At first the model has no opinion: 0.5. The update moves each weight in proportion to how much the two answers differ on that feature, and by less as the model grows more confident. Politeness gets a **negative** weight here, since the winner had less of it. From one comparison the model cannot know which difference the rater cared about; only many pairs that vary the features separately can untangle them.

## In a real system

The reward model is itself a language model with a single output number, and it is only as good as the raters, their instructions and their agreement.

## Practise

<details><summary>What can a reward model never learn?</summary>
Anything the raters could not see, such as whether a confident claim is false when they did not check.
</details>

## Key terms

* **Preference pair:** two answers and which one was chosen.
