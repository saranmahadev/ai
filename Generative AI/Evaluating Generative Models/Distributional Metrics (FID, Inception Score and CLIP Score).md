Images have no single right answer, so compare **collections**: does the set of generated images look like the set of real ones?

**You need:** [[n-gram Overlap Metrics (BLEU and ROUGE)]].

## Why compare sets

One generated picture of a dog cannot be wrong by comparison with one particular real dog. What can be checked is whether, over thousands of samples, the kinds of things and their variety match.

## Fréchet Inception Distance

Turn every image into features with a fixed network, fit a Gaussian to each set, and measure the distance:

$$d^2 = \lVert \mu_r - \mu_g \rVert^2 + \operatorname{Tr}\big(\Sigma_r + \Sigma_g - 2(\Sigma_r\Sigma_g)^{1/2}\big)$$

Lower is better.

## What it cannot see

Only the mean and covariance are compared. Here are two very different sets:

```python
import numpy as np
rng = np.random.default_rng(0)

def fid(a, b):
    ca, cb = np.cov(a.T), np.cov(b.T)
    root = np.sum(np.sqrt(np.maximum(np.linalg.eigvals(ca @ cb).real, 0)))
    return np.sum((a.mean(0) - b.mean(0)) ** 2) + np.trace(ca) + np.trace(cb) - 2 * root

real = rng.normal(size=(20000, 2))
good = rng.normal(size=(20000, 2))
four_points = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])[rng.integers(0, 4, 20000)].astype(float)

print(f"real against more real data:     {fid(real, good):.3f}")
print(f"real against only four outputs:  {fid(real, four_points):.3f}")
```

```output
real against more real data:     0.000
real against only four outputs:  0.000
```

A generator that only ever produces four things scores almost perfectly.

## Reading the failure

Four outputs repeated have, by construction, the same mean and covariance as the real data, so the distance is 0.000. The case is contrived to show the principle: a few summary numbers cannot capture a whole distribution. Look at samples, and pair the metric with a coverage measure.

## The others

* **Inception Score:** confident classifications and a spread of classes. It never looks at real data.
* **CLIP score:** similarity between an image and its prompt. It rewards mentioning the right objects, not placing them correctly.

FID depends on the sample size and preprocessing, so compare only like with like. Source: [Heusel and others, 2017](https://arxiv.org/abs/1706.08500).

## Practise

<details><summary>Why report several metrics?</summary>
Each is blind to something: quality, variety or faithfulness to the prompt.
</details>

## Key terms

* **Feature space:** the network representation in which images are compared.
