Pick the test from two things: **what kind of outcome** you measured, and **whether the groups are the same subjects or different ones**.

**You need:** [[Hypothesis Testing and P-values]].

## The guide

| Question | Outcome | Test |
| --- | --- | --- |
| two separate groups | numbers, roughly symmetric or large samples | Welch's t-test |
| two separate groups | skewed or ranked, small samples | Mann–Whitney U |
| same subjects twice | numbers | paired t-test |
| same subjects twice | skewed or ranked differences | Wilcoxon signed-rank |
| two separate groups | yes or no | two-proportion z-test; Fisher's exact test if counts are small |
| two classifiers, same test cases | right or wrong | McNemar's test |
| two categorical variables | counts in a table | chi-square test |
| three or more groups | numbers | ANOVA, or Kruskal–Wallis; then corrected pairwise tests |
| anything awkward | any | a permutation test |

Notes that matter:

* Use **Welch's** t-test by default; it does not assume equal variances.
* Mann–Whitney asks whether one group tends to be larger. It is not strictly a test of medians.
* The t-test concerns means. With skewed data, ask whether the mean or the typical case is what you care about; testing logs compares ratios.
* Independence is the assumption that most often fails: many rows from one user are not many users.

## Two questions settle most cases

Is the outcome a number, a rank or a yes/no? Were the two results measured on the same items? Answer both before opening any library.

## Paired data needs a paired test

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(3)
difficulty = rng.normal(0, 10, 60)                     # 60 test prompts
before = 50 + difficulty + rng.normal(0, 2, 60)
after = 51.5 + difficulty + rng.normal(0, 2, 60)

def p_value(z): return erfc(abs(z) / sqrt(2))          # normal approximation, fine for n = 60
welch = (after.mean() - before.mean()) / sqrt(after.var(ddof=1) / 60 + before.var(ddof=1) / 60)
d = after - before
paired = d.mean() / (d.std(ddof=1) / sqrt(60))
print("unpaired", round(float(welch), 2), round(p_value(welch), 3))
print("paired  ", round(float(paired), 2), f"{p_value(paired):.1e}")
```

```output
unpaired 0.98 0.327
paired   4.95 7.2e-07
```

The same numbers: ignoring the pairing buries the effect under differences between prompts.

## McNemar

Only the cases where the two classifiers **disagree** carry information. With b cases only A got right and c only B got right, (b − c)²/(b + c) follows chi-square with one degree of freedom.

```python
for b, c in ((10, 30), (210, 230)):
    z = (b - c) / sqrt(b + c)
    print(b, c, round(z * z, 2), round(p_value(z), 3))
```

```output
10 30 10.0 0.002
210 230 0.91 0.34
```

Both pairs differ by 20. Only the first is surprising. With fewer than about 25 disagreements, use the exact binomial version.

## Practise

<details><summary>Satisfaction scores from 1 to 5 for two separate groups of 15. Which test?</summary>
Mann–Whitney, or a permutation test.
</details>

## Key terms

* **Paired test:** compares differences within the same subjects.
* **McNemar's test:** compares two classifiers through their disagreements.
