How many people will ring the hotline tomorrow? The answer is 0, 1, 2 or 30. It is never −4, and never 7.3. Linear regression knows none of this. **Poisson regression** is the small change that does.

**You need:** [[Linear Regression in Practice]] and [[Discrete Distributions]].

## What goes wrong with a straight line

* It predicts negative calls on quiet days.
* It trusts all days alike. But a day with 400 calls naturally varies more than a day with 4.
* It **adds** effects: "rain brings 5 more calls". More likely, rain **multiplies** them: "a quarter more".

## Two changes

**1. Predict the logarithm.** Let the weighted sum give the log of the expected count:

$$\ln \mu = w \cdot x + b \qquad\text{so}\qquad \mu = e^{w \cdot x + b}$$

Now μ is always positive, and every feature multiplies. A weight of 0.22 means e^0.22 ≈ 1.25 times as many.

**2. Use the right kind of chance.** Counts of independent events follow a [[Discrete Distributions|Poisson distribution]], whose variance is equal to its mean. So the model expects big days to vary more. Training maximises the probability of the counts that were seen ([[Maximum Likelihood]]).

```python
import numpy as np
from sklearn.linear_model import LinearRegression, PoissonRegressor
rng = np.random.default_rng(1)
n = 4000
monday, rain, age = rng.random(n) < 0.2, rng.random(n) < 0.3, rng.uniform(0, 5, n)      # age of the product in years
mean = np.exp(2.0 + 0.5 * monday + 0.25 * rain - 0.7 * age)
calls = rng.poisson(mean)
X = np.column_stack([monday, rain, age]).astype(float)

line = LinearRegression().fit(X, calls)
count = PoissonRegressor(alpha=0).fit(X, calls)
print("negative predictions, straight line:", int((line.predict(X) < 0).sum()), "of", n, "  Poisson:", int((count.predict(X) < 0).sum()))
for name, w, truth in zip(["monday", "rain", "one year older"], count.coef_, [0.5, 0.25, -0.7]):
    print(f"{name:15} multiplies the calls by {np.exp(w):.2f}   (truth {np.exp(truth):.2f})")
```

```output
negative predictions, straight line: 643 of 4000   Poisson: 0
monday          multiplies the calls by 1.66   (truth 1.65)
rain            multiplies the calls by 1.28   (truth 1.28)
one year older  multiplies the calls by 0.50   (truth 0.50)
```

The result can be read out in a meeting: "On Mondays we get about 1.6 times as many calls."

## A family of models

Look at what was changed. The weighted sum stayed. We chose a **distribution** that fits the kind of answer, and a **link** between the sum and its mean. Other choices give other models:

| The answer is | Distribution | Link | You know it as |
| --- | --- | --- | --- |
| any number | normal | none | linear regression |
| yes or no | Bernoulli | logit | logistic regression |
| a count | Poisson | log | this lesson |
| a positive amount, such as a claim | gamma | log | common in insurance |

They are called **generalised linear models**, and the family was set out by [Nelder and Wedderburn (1972)](https://doi.org/10.2307/2344614). Once you see the pattern, you can pick the right one by asking "what kind of number is this?".

## Rates and exposure

Town A had 40 accidents, town B 10. But A has ten times the people. What you want to model is the **rate**. Divide by the population, and give larger towns more weight, since their rates are steadier:

`PoissonRegressor().fit(X, accidents / people, sample_weight=people)`

The same holds for clicks per view, faults per machine hour and words per page.

## When the spread is too large

Poisson insists that variance equals mean. Real counts are often wilder: one unhappy customer rings five times, or an outage brings everybody at once. Check it:

```python
def spread(y, mu):
    return ((y - mu) ** 2 / mu).mean()                     # about 1 if the counts are Poisson

mu = count.predict(X)
bursty = rng.poisson(mean * rng.gamma(1.5, 1 / 1.5, n))      # the same average, but moody days
mu2 = PoissonRegressor(alpha=0).fit(X, bursty).predict(X)
print(f"steady calls: {spread(calls, mu):.2f}   bursty calls: {spread(bursty, mu2):.2f}")
```

```output
steady calls: 0.98   bursty calls: 2.70
```

Well above 1 means **overdispersion**. The expected values are still fine. But everything you say about certainty is too bold: you plan for 12 calls at most, and get 25. A **negative binomial** model has a knob for the extra spread.

A second pattern is too many **zeros**: people who never ring, because they don't own the product. Then two questions hide in one. Predict first whether there is a count at all, and then how large.

## Trees can do it too

Gradient boosting libraries offer a Poisson loss (`loss="poisson"`). If your effects are bent and mixed, use that, for the same reasons.

## Practise

<details><summary>A weight is −0.1. What does one more unit of that feature do?</summary>
It multiplies the count by e^(−0.1) ≈ 0.90: about 10% fewer.
</details>

<details><summary>Should you use Poisson regression for the number of correct answers out of 20?</summary>
No. That count has a ceiling. It is a binomial: 20 yes-or-no questions.
</details>

## Key terms

* **Poisson regression:** a model for counts, in which features multiply the expected number.
* **Generalised linear model:** a weighted sum, a link and a distribution that suits the answer.
* **Overdispersion:** counts that vary more than the model allows.
