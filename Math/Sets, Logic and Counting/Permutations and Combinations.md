A **permutation** is a selection where **order matters**, a **combination** one where it does not. Gold, silver and bronze are a permutation; a committee of three is a combination.

**You need:** [[Counting Rules]] and [[Sums and Products]].

## Factorials

n things can be lined up in n! = n × (n − 1) × … × 1 ways: n choices for the first place, n − 1 for the next, and so on. 0! is 1, since there is one way to arrange nothing.

## Why divide

Choose 3 from 5 in order: 60 ways. But the committee Ana, Ben, Cy is the same in any of its 6 orders, each counted separately among the 60. So there are 60 / 6 = 10 committees.

## Pick k of n

With order: P(n, k) = n!/(n − k)!. Without order, divide out the k! orderings of each selection:

C(n, k) = n! / (k! (n − k)!)

```python
from math import comb, perm
from itertools import permutations, combinations

print(len(list(permutations("ABCDE", 2))), perm(5, 2))
print(len(list(combinations("ABCDE", 2))), comb(5, 2))
print("5-card hands:", f"{comb(52, 5):,}")
```

```output
20 20
10 10
5-card hands: 2,598,960
```

Note C(n, k) = C(n, n − k): choosing who is in is choosing who is out.

## Pascal's triangle

Either a particular item is chosen or it is not, so C(n, k) = C(n − 1, k − 1) + C(n − 1, k). Each entry is the sum of the two above.

```python
row = [1]
for n in range(6):
    print(" ".join(map(str, row)).center(24))
    row = [1] + [a + b for a, b in zip(row, row[1:])] + [1]
```

```output
           1
          1 1
         1 2 1
        1 3 3 1
       1 4 6 4 1
     1 5 10 10 5 1
```

Row n also gives the coefficients of (a + b)ⁿ, which is why they are called **binomial coefficients**.

## Exactly k successes

The chance of exactly k heads in n fair flips is C(n, k)/2ⁿ. With an unfair chance p each arrangement has probability pᵏ(1 − p)ⁿ⁻ᵏ.

```python
def exactly(k, n, p):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)

print(exactly(2, 5, 0.5))
print("a 90% model gets 9 or 10 of 10:", round(exactly(9, 10, 0.9) + exactly(10, 10, 0.9), 3))
```

```output
0.3125
a 90% model gets 9 or 10 of 10: 0.736
```

Even a model that is right 90% of the time scores below 9 out of 10 more than a quarter of the time. Small test sets are noisy.

## Practise

<details><summary>How many ways to choose 3 features from 10?</summary>
120.
</details>

## Key terms

* **Factorial:** the number of orderings of n things.
* **Binomial coefficient:** the number of ways to choose k of n.
