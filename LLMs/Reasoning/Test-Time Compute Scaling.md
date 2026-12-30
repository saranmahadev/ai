Accuracy can be bought **when answering**: think longer, or try more often.

**You need:** [[Tree-of-Thought and Search-Based Reasoning]] and [[Self-Consistency and Best-of-N Sampling]].

## Two ways to use more attempts

```python
from math import comb
p = 0.4                                                 # one attempt is right
for n in (1, 5, 25, 101):
    verified = 1 - (1 - p) ** n                         # a checker picks any correct attempt
    wrong = (1 - p) / 3                                 # errors spread over three wrong answers
    vote = 0
    for right in range(n + 1):
        for w1 in range(n - right + 1):
            for w2 in range(n - right - w1 + 1):
                w3 = n - right - w1 - w2
                votes = [right, w1, w2, w3]
                if right == max(votes):                        # ties are broken at random
                    ways = comb(n, right) * comb(n - right, w1) * comb(n - right - w1, w2)
                    vote += ways * p ** right * wrong ** (n - right) / votes.count(right)
    print(f"{n:3} attempts: with a checker {verified:6.1%}   majority vote {vote:6.1%}")
```

```output
  1 attempts: with a checker  40.0%   majority vote  40.0%
  5 attempts: with a checker  92.2%   majority vote  50.9%
 25 attempts: with a checker 100.0%   majority vote  79.9%
101 attempts: with a checker 100.0%   majority vote  98.9%
```

With a checker, attempts add up quickly. Voting helps too, but only if the correct answer is **more common** than any single wrong one; a shared mistake wins every vote.

## Choices

* Reason longer in one chain.
* Sample many and vote or verify.
* Search.

[Snell and others (2024)](https://arxiv.org/abs/2408.03314) found that for some problems extra inference compute beats a much larger model. It also multiplies cost and delay, so spend it on hard questions only.

## Practise

<details><summary>When is one attempt enough?</summary>
When the task is easy or the model is already consistently right or wrong.
</details>

## Key terms

* **Test-time compute:** computation spent while answering.
