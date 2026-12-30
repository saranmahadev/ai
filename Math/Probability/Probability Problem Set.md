Twelve problems that mix the chapter's ideas. Try each on paper before opening the answer, then check the ones you can by simulation.

**You need:** [[Bayes Theorem]], [[Expectation]], [[Variance and Standard Deviation]] and [[Discrete Distributions]].

## How to use it

Decide on the sample space and what is given before calculating. If your answer differs from the one shown, simulate: it will tell you which of you is right, and the code usually reveals the assumption that differed.

## Events and conditioning

<details><summary>1. A family has two children and at least one is a girl. How likely are both girls?</summary>
Of GG, GB, BG, three have a girl, one has two: 1/3. (This assumes equal, independent sexes and that you learned only "at least one".)
</details>

<details><summary>2. Three doors hide one prize. You pick one; the host, who knows, opens another empty one. Should you switch?</summary>
Yes. Your first pick wins 1/3 of the time, so switching wins 2/3. This relies on the host always opening an empty door.
</details>

<details><summary>3. Two bags: one has 2 red balls, one has 1 red and 1 blue. A random bag gives a red ball. How likely is it the all-red bag?</summary>
0.5 × 1 / (0.5 × 1 + 0.5 × 0.5) = 2/3.
</details>

<details><summary>4. A classifier flags 95% of fraud and 1% of honest payments. 0.1% of payments are fraud. What share of flags are fraud?</summary>
0.00095 / (0.00095 + 0.01 × 0.999) ≈ 8.7%.
</details>

## Expectation and variance

<details><summary>5. How many rolls of a die, on average, to see a six?</summary>
Geometric with p = 1/6: 6.
</details>

<details><summary>6. How many rolls, on average, to see all six faces?</summary>
The waits are 6/6, 6/5, …, 6/1 and add to 14.7.
</details>

<details><summary>7. A walk steps +1 or −1 with equal chance. What are the mean and standard deviation after 100 steps?</summary>
0 and √100 = 10.
</details>

<details><summary>8. An average of 25 measurements has standard error 2. What is one measurement's standard deviation?</summary>
2 × √25 = 10.
</details>

## Distributions

<details><summary>9. A server fails independently with probability 0.02. What is the chance that at least one of 50 fails?</summary>
1 − 0.98⁵⁰ ≈ 0.636.
</details>

<details><summary>10. A page gets 3 errors an hour on average. How likely is an hour with none? (Poisson.)</summary>
e^(−3) ≈ 0.050.
</details>

<details><summary>11. A test set of 400 gives 80% accuracy. Give a rough 95% range.</summary>
Standard error √(0.8 × 0.2/400) = 0.02, so about 76% to 84%.
</details>

<details><summary>12. X is standard normal. Are X and X² independent? Correlated?</summary>
Not independent: X² is determined by X. Not correlated: E[X³] = 0.
</details>

## Check by simulation

```python
import numpy as np
rng = np.random.default_rng(0)
N = 200_000

prize, pick = rng.integers(3, size=N), rng.integers(3, size=N)
print("switching wins", round(float(np.mean(prize != pick)), 3))

rolls = rng.integers(6, size=(N, 200))
first_seen = np.stack([(rolls == face).argmax(axis=1) for face in range(6)])
print("all six faces", round(float((first_seen.max(axis=0) + 1).mean()), 2))

print("at least one failure", round(float(np.mean(rng.binomial(50, 0.02, N) > 0)), 3))
```

```output
switching wins 0.666
all six faces 14.7
at least one failure 0.636
```

## Key terms

* **Simulation:** checking an answer by sampling the process.
