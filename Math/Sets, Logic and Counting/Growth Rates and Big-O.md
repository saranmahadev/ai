**Big-O** says how the work or memory of a method grows as the input grows, ignoring constant factors. It decides whether something that works on a hundred items still works on a hundred million.

**You need:** [[Logarithms]], [[Exponents and Roots]] and [[Areas, Volumes and Scaling]].

## The common shapes

| Name | Big-O | Example | Double the input and the work |
| --- | --- | --- | --- |
| constant | O(1) | read one array entry | stays the same |
| logarithmic | O(log n) | binary search | grows by one step |
| linear | O(n) | read everything once | doubles |
| n log n | O(n log n) | good sorting | a bit more than doubles |
| quadratic | O(n²) | compare every pair | quadruples |
| exponential | O(2ⁿ) | try every subset | is squared |

Formally, f is O(g) if beyond some size f(n) never exceeds a fixed multiple of g(n). So 3n² + 50n + 7 is O(n²).

```bench
id: big-o-race
title: Growth-rate race
fallback: A slider sets the input size and the bench plots and tabulates log n, n, n log n, n squared and 2 to the n.
```

**Try this**

1. Slide n from 1 to 20. Which curves cross, and where?
2. Switch on the logarithmic axis. What shape does 2ⁿ take?

## Why constants are dropped

We care what happens as inputs grow. Whether a step takes 1 or 5 microseconds changes the time by a fixed factor. Whether the number of steps grows as n or n² changes whether the job finishes at all.

## Count it in code

```python
def pair_checks(items):
    count = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            count += 1
    return count

for n in (100, 200, 400):
    print(n, pair_checks(range(n)))
```

```output
100 4950
200 19900
400 79800
```

Doubling n roughly quadruples the count, which is n(n − 1)/2.

## What the notation hides

Constants matter in practice. A quadratic method with tiny steps can beat a linear one with large overheads for every size you will meet. And two methods of the same order can differ greatly because one suits the hardware: matrix multiplication on a graphics processor is the famous case.

## In AI

| Operation | Cost |
| --- | --- |
| Predict with a linear model of d features | O(d) |
| Nearest neighbour among n points, by brute force | O(nd) |
| Self-attention over n tokens | O(n²) in n |
| Choosing the best subset of d features | O(2ᵈ) |

## Practise

<details><summary>A method is O(n²) and takes 1 second for 10,000 items. Roughly how long for a million?</summary>
10,000 seconds, close to three hours.
</details>

## Key terms

* **Big-O:** an upper bound on growth, ignoring constants.
* **Quadratic, exponential:** growth with n² and with 2ⁿ.
