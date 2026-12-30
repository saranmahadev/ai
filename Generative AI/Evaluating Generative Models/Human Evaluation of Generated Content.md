For quality, people are the reference. Asking them well is a method of its own.

**You need:** [[Distributional Metrics (FID, Inception Score and CLIP Score)]].

## From wins to ratings

Each system gets a number so that the gap between two predicts how often one is preferred. A 400-point gap on the Elo scale means about 10 to 1; an 83-point gap, A against B here, means about 62% to 38%.

## Compare in pairs

"Which of these two is better?" is easier and more consistent than "score this out of ten". Ratings are then fitted from the wins:

```python
ratings = {"A": 1500.0, "B": 1500.0, "C": 1500.0}
import random
random.seed(0)
true_strength = {"A": 3.0, "B": 2.0, "C": 1.0}

def expected(a, b):
    return 1 / (1 + 10 ** ((ratings[b] - ratings[a]) / 400))

for _ in range(3000):
    a, b = random.sample("ABC", 2)
    won = random.random() < true_strength[a] / (true_strength[a] + true_strength[b])
    change = 8 * (won - expected(a, b))
    ratings[a] += change
    ratings[b] -= change

print({k: round(v) for k, v in ratings.items()})
```

```output
{'A': 1605, 'B': 1522, 'C': 1373}
```

```bench
id: human-eval-elo
title: Ratings from votes
fallback: Record which of two outputs wins and watch the ratings move.
```

## What the ratings hide

They say which system people preferred on **these** prompts, judged by **these** people. They do not say either system is good, or why. Read comments and failures beside the number, and report how many comparisons it rests on.

## Get it right

* Randomise which side each system appears on.
* Write down what "better" means, with examples.
* Use several raters and measure how much they **agree**.
* Watch for preference for longer or more confident answers.

A language model used as judge is cheap and consistent but shares these biases; check it against people ([Zheng and others, 2023](https://arxiv.org/abs/2306.05685)).

## Practise

<details><summary>Raters agree only slightly more than chance. What does that mean?</summary>
The instructions or the question are unclear, or there is no real difference to find.
</details>

## Key terms

* **Inter-rater agreement:** how often raters give the same judgement.
