**Induction** proves a statement for every whole number at once. Show it holds at the start, and show that whenever it holds for one number it holds for the next. Like dominoes: push the first, and each knocks over its neighbour.

**You need:** [[Reading Proofs and Quantifiers]] and [[Sums and Products]].

## The two steps

Claim: 1 + 2 + … + n = n(n + 1)/2.

* **Base.** For n = 1 both sides are 1.
* **Step.** Assume it holds for n. Then for n + 1 the sum is n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2, which is the formula with n + 1 in place of n.

Both steps are needed. Without the base, you have a chain with no first domino.

## What the step really promises

The step never proves any single case on its own. It proves a link: if this one holds, so does the next. The base case supplies the first true one, and the links carry it onward.

## Testing is not proving, but test anyway

A quick check catches a wrong formula before you try to prove it.

```python
print(all(sum(range(1, n + 1)) == n * (n + 1) // 2 for n in range(1, 2000)))
print([sum(2 * k - 1 for k in range(1, n + 1)) for n in range(1, 6)])
```

```output
True
[1, 4, 9, 16, 25]
```

The second line suggests a new claim: the first n odd numbers add to n². Step: n² + (2(n + 1) − 1) = n² + 2n + 1 = (n + 1)².

## Induction and recursion

A recursive program has the same shape: a base case and a step that uses a smaller case. Proving it correct **is** induction.

```python
def power(x, n):
    if n == 0:
        return 1                      # base
    half = power(x, n // 2)           # assume correct for smaller n
    return half * half * (x if n % 2 else 1)

print(power(3, 13), 3 ** 13)
```

```output
1594323 1594323
```

This needs no more than about 2 log₂ n multiplications, not n.

## Where it appears

The same reasoning supports backpropagation: if the gradients are right for one layer, the chain rule makes them right for the layer before.

## Practise

<details><summary>Prove that 2ⁿ > n for all n ≥ 1.</summary>
Base: 2 > 1. Step: 2ⁿ⁺¹ = 2 × 2ⁿ > 2n ≥ n + 1.
</details>

## Key terms

* **Base case:** the first statement, proved directly.
* **Inductive step:** from one case to the next.
