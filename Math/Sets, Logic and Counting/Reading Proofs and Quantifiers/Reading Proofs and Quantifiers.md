A **proof** shows a statement is true in every case. **Quantifiers**, "for all" and "there exists", say how many cases a statement covers. Reading them carefully tells you what a result really promises.

**You need:** [[Logic and Truth Tables]].

## For all, there exists

* ∀ x: P(x). Every x has property P. One **counterexample** disproves it.
* ∃ x: P(x). At least one does. One **example** proves it.

Negation swaps them: "not every swan is white" means "some swan is not white".

```python
def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

print(all(is_prime(n * n + n + 41) for n in range(40)))
print("first n where n*n + n + 41 is not prime:", next(n for n in range(100) if not is_prime(n * n + n + 41)))
```

```output
True
first n where n*n + n + 41 is not prime: 40
```

That formula gives primes for n = 0 to 39 and then fails. Forty examples were not a proof.

## Order matters

"For every input there is a setting that works" allows a different setting for each input. "There is a setting that works for every input" demands one setting for all. The second is far stronger.

```python
inputs, settings = [0, 1], [0, 1]
works = lambda x, s: x == s
print("for each input, some setting:", all(any(works(x, s) for s in settings) for x in inputs))
print("one setting for all inputs: ", any(all(works(x, s) for x in inputs) for s in settings))
```

```output
for each input, some setting: True
one setting for all inputs:  False
```

## Who chooses first

In "for every input there is a setting", the challenger picks the input and you answer. In "there is a setting for every input", you must commit before seeing it.

## Two ways to argue

**Direct.** The sum of two even numbers is even: they are 2m and 2n, so the sum is 2(m + n).

**Contradiction.** There is no largest prime. Suppose a finite list held them all. Multiply them and add 1. No prime on the list divides the result, since each leaves remainder 1. But every number above 1 has a prime divisor, so one is missing.

The third great method, induction, has its own lesson: [[Proof by Induction]].

## Reading a claim in machine learning

"Gradient descent converges for every convex, smooth function with a small enough step" is a ∀ statement with conditions. It promises nothing when the function is not convex, as a neural network's loss usually is not. Always find the conditions.

## Practise

<details><summary>Negate "every model in the list passes all tests".</summary>
Some model in the list fails at least one test.
</details>

## Key terms

* **Counterexample:** a single case that breaks a "for all" claim.
* **Contradiction:** proving a claim by showing its opposite is impossible.
