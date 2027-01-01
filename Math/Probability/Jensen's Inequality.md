Averaging and then applying a function is not the same as applying the function and then averaging. **Jensen's inequality** says which of the two is larger, and it needs to know only one thing: which way the function bends.

**You need:** [[Expectation]] and [[Higher Derivatives and Curvature]].

## A drive of 90 kilometres

On half of all days the road is clear, and you drive at 90 km/h. On the other half it is jammed, and you crawl at 30. That is 60 on average, so the trip should take an hour and a half on average. Does it?

```python
speeds = [90, 30]
average_speed = sum(speeds) / 2
print("time at the average speed:", 90 / average_speed, "hours")
print("average of the two times: ", sum(90 / s for s in speeds) / 2, "hours")
```

```output
time at the average speed: 1.5 hours
average of the two times:  2.0 hours
```

Half an hour is missing from the quick calculation. The slow day costs far more than the fast day saves.

Time as a function of speed, 90/s, **bends upwards**. That is all it takes.

![A curve that bends upwards, with a straight chord between two of its points. The middle of the chord lies above the curve.](_figures/jensen.svg)

The average of two results lies on the chord. The result at the average lies on the curve. For a curve that bends upwards, the chord is always above.

## The statement

For a **convex** function f, one that bends upwards everywhere:

$$E[f(X)] \ge f(E[X])$$

For a **concave** one, such as the logarithm or the square root, the sign turns round:

$$E[\ln X] \le \ln E[X]$$

For a straight line, both sides are equal. They are also equal when X never varies.

## Why it is true

Draw the tangent to f at the average μ. A convex curve never goes below its tangent, so for every x:

$$f(x) \ge f(\mu) + f'(\mu)(x - \mu)$$

Now average both sides. The last term vanishes, because the average of x − μ is zero. What remains is E[f(X)] ≥ f(μ). That is the whole proof.

## You have met it already

With f(x) = x², it says E[X²] ≥ E[X]². The gap between the two has a name: it is the **variance**. So for squares, the gap measures how much X spreads, and the same holds roughly for any f: more spread and more bend make a bigger gap.

## Why several models beat one

Cross-entropy is convex in the probability given to the right answer. So the loss of the **averaged** prediction is never more than the average of the losses:

```python
import numpy as np
rng = np.random.default_rng(0)
p = rng.uniform(0.2, 0.95, size=(5, 1000))      # five models: probability given to the right answer, 1000 cases
each = -np.log(p).mean(axis=1)
together = -np.log(p.mean(axis=0)).mean()
print("losses of the five models:", each.round(3))
print(f"their average {each.mean():.3f}   loss of the averaged prediction {together:.3f}")
print("cases where averaging did worse than the average model:", int((-np.log(p.mean(0)) > (-np.log(p)).mean(0) + 1e-12).sum()))
```

```output
losses of the five models: [0.61  0.668 0.641 0.643 0.631]
their average 0.639   loss of the averaged prediction 0.570
cases where averaging did worse than the average model: 0
```

Not one case in a thousand goes the other way. Notice what is promised, though. The averaged prediction beats the **average** model. It need not beat the best one.

## Where it turns up

* **Information theory.** That one distribution can never cost less than the truth ([[KL Divergence]]) is Jensen applied to the logarithm.
* **Hidden variables.** Many models need the logarithm of an average, which is hard, and use the average of a logarithm, which is easy. Jensen says the easy one is never larger, so it is a safe **lower bound** ([[Evidence Lower Bound]]).
* **Planning.** A schedule built from average durations is too optimistic whenever delays hurt more than early finishes help.

## Where people go wrong

* **Turning the sign round.** Test with two numbers. For squares of 0 and 2: average of squares 2, square of the average 1. Convex, so the average of f is larger.
* **Averaging ratios and rates.** Average the times, and not the speeds, or work from totals.
* **Correcting a log.** If you predict ln(price) and apply exp to the average prediction, you get less than the average price.

## Practise

<details><summary>A model predicts the logarithm of a house price, and is right on average. Is exp of the prediction right on average?</summary>
No, it is too low. exp is convex, so E[exp(Y)] ≥ exp(E[Y]).
</details>

<details><summary>Is the average of √X larger or smaller than √ of the average?</summary>
Smaller or equal. The square root bends downwards.
</details>

## Key terms

* **Convex function:** one whose graph bends upwards, so that a chord never passes below it.
* **Jensen's inequality:** for a convex function, the average of the results is at least the result of the average.

## Sources

* J. L. W. V. Jensen, [Sur les fonctions convexes et les inégalités entre les valeurs moyennes](https://doi.org/10.1007/bf02418571), *Acta Mathematica*, 1906.
