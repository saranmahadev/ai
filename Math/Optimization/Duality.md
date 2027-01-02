You are bargaining over a house and want to know the highest price the buyer will pay. You could push the offers up from below. Or you could look for arguments why it **cannot** be more than some figure, and push that figure down. If the two meet, you know the answer, and you can prove it. Many optimisation problems have such a second side. It is called the **dual**.

**You need:** [[Linear Programming]] and [[Constraints and Lagrange Multipliers]].

## Proving that you can't do better

The bakery maximises 2x + 5y, with flour x + y ≤ 80 and oven x + 4y ≤ 200. It earns 280. How do you convince somebody that 300 is impossible, without trying every plan?

Mix the limits. Take the flour limit once, and add the oven limit once:

(x + y) + (x + 4y) ≤ 80 + 200, that is **2x + 5y ≤ 280**

There is the proof, in one line. Every plan that is allowed earns at most 280. And we have one that earns 280. So it is the best, and no search is needed.

## The dual problem

We used the limits with weights 1 and 1. Other weights give other bounds. With weights u for flour and v for oven:

* The mixture must cover the earnings: u + v ≥ 2 for a loaf, and u + 4v ≥ 5 for a cake.
* Then no plan can earn more than 80u + 200v.
* So look for the **smallest** such bound.

That is another linear program. It minimises where the first one maximised, and has one unknown for each limit.

```python
best = None
for i in range(0, 401):
    u = i / 100
    v = max(2 - u, (5 - u) / 4, 0)                 # the smallest v that covers both products
    bound = 80 * u + 200 * v
    if best is None or bound < best[0] - 1e-9:
        best = (bound, u, v)
    if i in (0, 50, 100, 200):
        print(f"u = {u:.2f}, v = {v:.2f}: nobody can earn more than {bound:.0f}")
print("smallest bound: %.0f with u = %.2f, v = %.2f" % best)
```

```output
u = 0.00, v = 2.00: nobody can earn more than 400
u = 0.50, v = 1.50: nobody can earn more than 340
u = 1.00, v = 1.00: nobody can earn more than 280
u = 2.00, v = 0.75: nobody can earn more than 310
smallest bound: 280 with u = 1.00, v = 1.00
```

The smallest bound is equal to the best plan. And the weights are the shadow prices: what a unit of flour and a unit of oven time are worth.

## Always a bound, often equal

* **Weak duality:** every value of the dual is a bound for every value of the original. This always holds, even for the nastiest problems.
* **Strong duality:** the best values are **equal**. It holds for linear programs and, under mild conditions, for convex problems.

The difference between the two is the **gap**. If a solver tells you "gap 1%", it has a plan and a proof that no plan is more than 1% better. That is a far stronger statement than "I have looked for a long time".

## With curves as well

The recipe works in general. To minimise f(x) with g(x) ≤ 0, give the limit a price λ ≥ 0 and take it into the goal:

$$d(\lambda) = \min_x \big[f(x) + \lambda\, g(x)\big]$$

For each λ this is a lower bound on the true minimum. At the real solution g is not positive, so the added term can only lower the value. The dual looks for the λ that gives the highest bound.

Try it. Minimise x² with the condition x ≥ 3, which is 3 − x ≤ 0. For a fixed λ, x² + λ(3 − x) is smallest at x = λ/2, and that gives d(λ) = 3λ − λ²/4.

```python
for lam in (0, 2, 4, 6, 8):
    print(f"λ = {lam}: the minimum is at least {3 * lam - lam ** 2 / 4}")
```

```output
λ = 0: the minimum is at least 0.0
λ = 2: the minimum is at least 5.0
λ = 4: the minimum is at least 8.0
λ = 6: the minimum is at least 9.0
λ = 8: the minimum is at least 8.0
```

The best bound is 9, at λ = 6, and 9 is indeed the smallest value of x² for x ≥ 3.

## Why go to the trouble?

* **The other side may be easier.** With a million unknowns and ten limits, the dual has just ten unknowns.
* **It can show something new.** The [[Machine Learning]] course has a famous example. Seen from its dual side, the support vector machine depends only on the **dot products** of the examples. That opened the way to curved boundaries.
* **Prices.** The dual answers the question "which limit hurts most?".
* **Honest stopping.** A small gap says that you may stop.

## Where it lets you down

For problems with many valleys, such as the training of networks, strong duality usually fails. The bound still holds, but may be far from the truth, and so is of little use.

## Practise

<details><summary>Someone claims a plan for the bakery that earns 285. What do you reply?</summary>
Add the flour limit to the oven limit: no allowed plan can earn more than 280. So theirs breaks a limit.
</details>

<details><summary>A solver finds a plan worth 950 and a bound of 1,000. What do you know?</summary>
The best plan is worth between 950 and 1,000. Yours is at most about 5% below it.
</details>

## Key terms

* **Dual problem:** the search for the best bound on the original problem.
* **Duality gap:** the distance between the best plan found and the best bound.
* **Strong duality:** when that gap closes completely.
