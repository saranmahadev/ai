A prompt that looks better on three examples may not be. Test prompts like code: a fixed set of cases, a clear check and enough of them.

**You need:** [[Prompt Design in Practice]].

## Why intuition fails here

Each case is a coin flip weighted by the prompt's true success rate. With few flips, luck outweighs a ten-point difference.

## How much can a small test tell you?

Suppose prompt A truly succeeds 80% of the time and prompt B 70%:

```python
import numpy as np
rng = np.random.default_rng(0)
for cases in (10, 50, 500):
    a = rng.binomial(cases, 0.8, 100_000) / cases
    b = rng.binomial(cases, 0.7, 100_000) / cases
    print(f"{cases:3} cases: the better prompt wins the comparison {np.mean(a > b):.0%} of the time")
```

```output
 10 cases: the better prompt wins the comparison 60% of the time
 50 cases: the better prompt wins the comparison 85% of the time
500 cases: the better prompt wins the comparison 100% of the time
```

With ten cases the worse prompt often looks as good or better.

## Compare on the same cases

Run both prompts on the **same** inputs and look only at the cases where they differ. A simple bootstrap gives a range for the difference:

```python
a = rng.random(100) < 0.8
b = rng.random(100) < 0.7
resample = rng.integers(0, 100, (10_000, 100))
difference = a[resample].mean(1) - b[resample].mean(1)
print(f"difference {a.mean() - b.mean():+.2f}, 95% range {np.quantile(difference, 0.025):+.2f} to {np.quantile(difference, 0.975):+.2f}")
```

```output
difference +0.05, 95% range -0.08 to +0.18
```

Here the observed difference is positive, but the range includes zero: on this evidence you cannot say which prompt is better.

## Reading the two results

With 10 cases the better prompt comes out ahead only 60% of the time, so 40% of such tests would keep the worse one or see a tie. With 500 it is almost certain. In the paired comparison, the range from −0.08 to +0.18 says the data are consistent with a small loss as well as a solid gain: collect more cases before switching.

## A working method

1. Collect real inputs, including awkward ones.
2. Write checks: exact match, a program, or a human or model judge with a rubric.
3. Change one thing at a time, and keep a held-out set you do not tune on.
4. Re-run when the model version changes.

## Practise

<details><summary>Why keep a held-out set?</summary>
Repeated tuning fits the prompt to the cases you look at.
</details>

## Key terms

* **Evaluation set:** fixed cases used to compare versions.
