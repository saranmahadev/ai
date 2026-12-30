An **inequality** compares with <, >, ≤ or ≥, and its answer is usually a whole **range** of values. It is solved like an equation with one exception: multiplying or dividing by a negative number reverses the direction.

**You need:** [[Equations and Solving]].

## Ranges

x > 3 is every number right of 3, not including 3. x ≥ 3 includes it. 1 ≤ x < 5 means both conditions at once.

## Why one rule differs

Adding the same amount to two numbers slides both along the line and keeps their order. Multiplying by a negative number reflects the line through zero, so the one that was further right ends up further left.

## The one surprise

2 < 5, but −2 > −5: negating mirrors the number line. So

| Step | −2x + 3 < 9 |
| --- | --- |
| subtract 3 | −2x < 6 |
| divide by −2, **reverse** | x > −3 |

## Absolute values

|x − c| < r means "x is within r of c", that is c − r < x < c + r. |x − c| > r is everything **outside**, which is two separate ranges.

This is how tolerances are written: |prediction − truth| ≤ 0.5, or "stop training when the loss changes by less than ε".

## A budget

A request must finish in under 200 ms. Setup takes 45 ms and each item 12 ms. Then 45 + 12n < 200, so n < 12.9, and since n is a whole number, at most 12.

```python
items = [n for n in range(100) if 45 + 12 * n < 200]
print("largest batch:", max(items))

predictions, truth = [2.4, 3.9, 5.6], [2.0, 4.0, 5.0]
print([abs(p - t) <= 0.5 for p, t in zip(predictions, truth)])
```

```output
largest batch: 12
[True, True, False]
```

## Constraints in models

Many quantities must obey inequalities: a probability is at least 0, a learning rate is positive, a support vector machine requires each example to be on the correct side **by a margin**. Choosing the best values subject to such limits is **constrained optimisation**.

## Practise

<details><summary>Solve 3 − x ≥ 5.</summary>
x ≤ −2.
</details>

<details><summary>Describe |x − 10| ≤ 2 without absolute values.</summary>
8 ≤ x ≤ 12.
</details>

## Key terms

* **Interval:** all numbers between two bounds.
* **Constraint:** a condition a solution must satisfy.
