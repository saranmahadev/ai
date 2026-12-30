An **equation** says two expressions are equal. **Solving** it means finding the values that make this true. Training a model is a vast version of the same question: which parameter values make the predictions match the data?

**You need:** [[Variables and Expressions]].

## The balance scale

Picture the two sides on a pair of scales. Adding or removing the same weight from both keeps them level. Every solving move is one of these, chosen to leave the unknown alone on one side.

## Keep the balance

Do the same thing to both sides, and undo operations with their opposites, until the unknown stands alone.

| Step | 7x − 4 = 3x + 8 |
| --- | --- |
| subtract 3x | 4x − 4 = 8 |
| add 4 | 4x = 12 |
| divide by 4 | x = 3 |

Check in the original: 7 × 3 − 4 = 17 and 3 × 3 + 8 = 17.

An equation can also have **no** solution (x + 1 = x + 2) or be true for **every** number (2(x + 1) = 2x + 2).

## Solving for a letter

The same moves rearrange formulas. From y = wx + b, the input that gives output y is x = (y − b)/w, provided w is not zero.

## When algebra runs out

x = cos x has no solution you can write with ordinary operations. It can still be solved numerically, by closing in on the answer. **Bisection** keeps an interval where the sign changes and halves it:

```python
from math import cos

def bisect(f, low, high, steps=40):
    for _ in range(steps):
        middle = (low + high) / 2
        if f(low) * f(middle) <= 0:
            high = middle
        else:
            low = middle
    return middle

root = bisect(lambda x: x - cos(x), 0, 1)
print(round(root, 6), round(cos(root), 6))
```

```output
0.739085 0.739085
```

Most equations in machine learning are solved this way, by repeated improvement. Gradient descent is another such method.

## Two unknowns

One equation cannot pin down two unknowns. Two can. From x + y = 10 and x − y = 4, adding gives 2x = 14, so x = 7 and y = 3. With thousands of unknowns this becomes [[Solving Linear Systems]].

## Practise

<details><summary>Solve 5 − 2x = 11.</summary>
x = −3.
</details>

<details><summary>A model is price = 2.2 × size + 35 (thousands). What size gives a price of 233?</summary>
(233 − 35)/2.2 = 90.
</details>

<details><summary>Solve 2x + y = 7 and x − y = 2.</summary>
Adding gives 3x = 9, so x = 3 and y = 1.
</details>

## Key terms

* **Solution:** a value that makes the equation true.
* **Numerical method:** approaching a solution by repeated steps.
