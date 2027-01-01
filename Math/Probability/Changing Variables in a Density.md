Pick a random number between 0 and 1, and square it. Every starting number was equally likely. The squares are not. To find their density you need one extra factor, and forgetting it is a classic mistake.

**You need:** [[Continuous Distributions]], [[Derivative Rules]] and [[Determinant]].

## Probability moves, density stretches

Think of the probability as sand spread evenly along a strip of rubber. Stretch a piece of the strip, and the same sand covers more length, so it lies thinner. Squeeze a piece, and it piles up.

The **amount** of sand on a piece never changes. The height of the pile does.

Squaring squeezes the numbers near 0: everything from 0 to 0.1 lands between 0 and 0.01. So the squares pile up near 0.

## The rule

Let Y = g(X), where g always rises or always falls. A small piece of width dx becomes a piece of width |g′(x)| dx. Keep the amount of sand equal on both:

$$f_Y(y)\,|dy| = f_X(x)\,|dx| \qquad\Rightarrow\qquad f_Y(y) = \frac{f_X(x)}{|g'(x)|}, \quad x = g^{-1}(y)$$

Divide by how much the function stretches at that point.

## Check it on the squares

For Y = X² with X uniform, f_X = 1, g′(x) = 2x and x = √y, so the density should be 1/(2√y).

```python
import numpy as np
rng = np.random.default_rng(0)
y = rng.random(1_000_000) ** 2
print("range           simulated   1/(2√y)   without the factor")
for lo, hi in ((0.00, 0.01), (0.10, 0.11), (0.50, 0.51), (0.98, 0.99)):
    share = ((y >= lo) & (y < hi)).mean()
    rule = np.sqrt(hi) - np.sqrt(lo)                    # the area under 1/(2√y) from lo to hi
    print(f"{lo:.2f} to {hi:.2f}      {share:.4f}      {rule:.4f}     {hi - lo:.4f}")
```

```output
range           simulated   1/(2√y)   without the factor
0.00 to 0.01      0.1002      0.1000     0.0100
0.10 to 0.11      0.0153      0.0154     0.0100
0.50 to 0.51      0.0071      0.0070     0.0100
0.98 to 0.99      0.0050      0.0050     0.0100
```

One number in ten ends up in the lowest hundredth of the range. Simply copying the old density over would have said one in a hundred.

## In several dimensions

A function that moves points in a plane stretches **areas**. How much it does so at a point is the size of the determinant of its table of derivatives, the [[Jacobian]]. The rule keeps its shape:

$$f_Y(y) = \frac{f_X(x)}{\left|\det J(x)\right|}$$

For a matrix, Y = AX, the stretch is the same everywhere: |det A|.

```python
A = np.array([[2.0, 1.0], [0.0, 1.5]])
x = rng.random((1_000_000, 2))                          # uniform on the unit square, density 1
y = x @ A.T
box = (abs(y[:, 0] - 1.5) < 0.05) & (abs(y[:, 1] - 0.75) < 0.05)   # a small box of area 0.01
print("simulated density:", (box.mean() / 0.01).round(3), "  1/|det A|:", round(1 / abs(np.linalg.det(A)), 3))
```

```output
simulated density: 0.34   1/|det A|: 0.333
```

## In logarithms

Models work with log-densities, where dividing becomes subtracting:

$$\ln f_Y(y) = \ln f_X(x) - \ln\left|\det J(x)\right|$$

A chain of ten steps just subtracts ten such terms. A family of generative models is built on this line. They turn simple noise into pictures by steps that can be undone, and can state the exact probability of each picture. They are called normalising flows, and belong to the [[Deep Learning]] course.

## Two places it catches people

**The peak moves.** Take a bell curve for X and let Y = eˣ. The most likely value of Y is **not** e to the most likely value of X, since the stretching changes the heights. The median does carry over, because it counts amounts, and amounts do not change. So "the most probable value" depends on the scale you measure in.

**Functions that fold.** x² on both sides of zero sends 2 and −2 to the same place. Then treat each branch separately, and add the densities.

## Practise

<details><summary>X is uniform on 0 to 1 and Y = 3X + 2. What is the density of Y?</summary>
1/3, on the range from 2 to 5. Adding 2 moves it without stretching.
</details>

<details><summary>Does the rule also apply to a die, where X is 1 to 6 and Y = X²?</summary>
No factor is needed. Separate values carry their probability with them: P(Y = 9) = P(X = 3) = 1/6. Only densities stretch.
</details>

## Key terms

* **Change of variables:** finding the density of a function of a random quantity, by dividing by the amount of stretching.
