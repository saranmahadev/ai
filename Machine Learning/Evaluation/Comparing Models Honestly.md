Model B scores 0.5 points higher than model A. Is it better, or lucky?

**You need:** [[Cross-Validation]], [[Bootstrap and Resampling]] and [[Hypothesis Testing and P-values]].

## Uncertainty on one score

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (100, 1000, 10_000):
    half = 1.96 * np.sqrt(0.85 * 0.15 / n)
    print(f"accuracy 0.85 on {n:5} examples: ± {half:.3f}")
```

```output
accuracy 0.85 on   100 examples: ± 0.070
accuracy 0.85 on  1000 examples: ± 0.022
accuracy 0.85 on 10000 examples: ± 0.007
```

## Reading the intervals

On 100 examples, 0.85 could easily be 0.78 or 0.92. A half-point gap between two models needs thousands of examples to see. Knowing the size of the noise comes before reading any leaderboard.

## Pair the comparison

Both models answer the **same** examples, so compare them example by example.

```python
n = 1000
hard = rng.random(n)
A = hard < 0.85
B = np.where(rng.random(n) < 0.04, ~A, A)
B = B | ((~A) & (rng.random(n) < 0.15))

diff = B.astype(float) - A.astype(float)
boot = np.array([diff[rng.integers(0, n, n)].mean() for _ in range(10_000)])
print(f"A {A.mean():.3f}  B {B.mean():.3f}  difference {diff.mean():+.3f}")
print("95% interval of the difference:", np.round(np.percentile(boot, [2.5, 97.5]), 3))
print("only A right:", int(np.sum(A & ~B)), " only B right:", int(np.sum(B & ~A)))
```

```output
A 0.848  B 0.839  difference -0.009
95% interval of the difference: [-0.026  0.008]
only A right: 44  only B right: 35
```

Only the examples on which they **disagree** carry information (the basis of McNemar's test).

## Reading the paired result

The difference is −0.009 with an interval from −0.026 to 0.008, which includes zero. The models disagree on 79 examples, split 44 to 35, not far from even. The data do not show that either is better.

## Seeds and repeats

Retrain with several random seeds. If the spread between seeds is as large as the gap between models, you have not shown a difference.

## Many comparisons

Try twenty variants and one will look good by chance ([[Hypothesis Testing and P-values]]). Keep a final test set for the single chosen model.

## More than the average

Compare by **subgroup**, by error type, and on cost, speed and size. A small gain in accuracy can hide a large loss on a minority group.

## Practise

<details><summary>Two models agree on every test example but 6. Can a 0.3-point gap be trusted?</summary>
Hardly: the whole evidence is six cases.
</details>

## Key terms

* **Paired comparison:** differences computed on the same examples.
