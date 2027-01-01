The rule of **maximum expected utility** says to choose the action with the highest average utility. The word is *utility*, not time or money. Once utility is measured properly, the rule explains caution, deadlines and why it can pay to find something out before deciding.

**You need:** [[Goals, Utility and Rationality]].

## A deadline changes the answer

The main corridor is fastest on average (31 s). Now suppose the parcel must arrive within 40 seconds, and being late at all is a failure. The utility is 1 if on time and 0 if not, so the expected utility is just the chance of being on time.

```python
routes = {"main corridor": (25, 0.30, 20), "back passage": (35, 0.05, 10), "lift": (40, 0.02, 15)}
for name, (usual, p, extra) in routes.items():
    on_time = (1 - p) * (usual <= 40) + p * (usual + extra <= 40)
    print(f"{name}: average {usual + p * extra:.1f} s, on time {on_time:.0%}")
```

```output
main corridor: average 31.0 s, on time 70%
back passage: average 35.5 s, on time 95%
lift: average 40.3 s, on time 98%
```

The ranking has reversed. The slowest route on average is now the best, because what matters is not the average time but the chance of crossing a line.

## Why sure things can beat bigger averages

Would you take 45 for certain, or a coin flip for 100 or nothing? The flip averages 50, yet many people take the 45. That is not necessarily a mistake: the second 50 may matter less to you than the first.

A utility that rises ever more slowly captures this. With utility equal to the square root of the amount:

```python
from math import sqrt
gamble = 0.5 * sqrt(100) + 0.5 * sqrt(0)
sure = sqrt(45)
print(f"gamble: {gamble:.2f}   sure 45: {sure:.2f}")
print("certain amount worth the same as the gamble:", gamble ** 2)
```

```output
gamble: 5.00   sure 45: 6.71
certain amount worth the same as the gamble: 25.0
```

An agent with this utility is **risk-averse**: the coin flip is worth only 25 in certain money to it. Daniel Bernoulli proposed the idea in 1738, using a logarithm. John von Neumann and Oskar Morgenstern later showed, in *Theory of Games and Economic Behavior* (1944), that if someone's preferences between gambles obey a few consistency rules, then they behave exactly as if maximising the expected value of some utility function.

That is a statement about consistent choosers. Real people often break the rules, so expected utility is a good design principle for machines and an imperfect description of humans.

## What is information worth?

Back to the time-only robot. Suppose that before leaving it could check a camera that says whether the main corridor is blocked.

* If **clear** (70% of the time), take the main corridor: 25 s.
* If **blocked** (30%), the main corridor would take 45 s, so take the back passage: 35.5 s on average.

```python
without = 31.0
with_camera = 0.7 * 25 + 0.3 * 35.5
print(f"with the camera: {with_camera:.2f} s, saving {without - with_camera:.2f} s")
```

```output
with the camera: 28.15 s, saving 2.85 s
```

So checking the camera is worth it if it takes less than 2.85 seconds. This is the **value of information**. Information that could not change your choice is worth nothing, however interesting it is.

## Where the camera's value comes from

The camera does not clear the corridor. It only lets the robot choose differently in the 30% of cases where it is blocked, saving 45 − 35.5 = 9.5 seconds then. Thirty percent of 9.5 is the 2.85 seconds.

## Quick check

<details><summary>If every route were on time with certainty, what would the camera be worth under the deadline utility?</summary>
Nothing. Whatever it showed, the utility of every choice would be 1, so it could not change the outcome that is being scored.
</details>

<details><summary>Two routes both average 30 s. One always takes 30; the other takes 10 or 50 with equal chance. With a 40 s deadline, which should the robot take?</summary>
The steady one: it is on time for certain, while the other is late half the time.
</details>

## Key terms

* **Maximum expected utility:** choosing the action whose probability-weighted utility is highest.
* **Risk aversion:** preferring a certain result to a gamble with the same or higher average.
* **Value of information:** how much better the expected result is if you learn something before deciding.
