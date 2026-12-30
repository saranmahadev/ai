Run several calls at once: on **different parts** of a task (sectioning) or on the **same** task several times (voting).

**You need:** [[Prompt Chaining]].

## Sectioning saves time

```python
import asyncio, time

async def review(section):
    await asyncio.sleep(0.2)                     # stands for a model call
    return f"{section}: ok"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(*(review(s) for s in ("security", "style", "tests")))
    print(results)
    print("about one call's time, not three:", time.perf_counter() - start < 0.4)

asyncio.run(main())
```

```output
['security: ok', 'style: ok', 'tests: ok']
about one call's time, not three: True
```

## Voting buys accuracy, if errors are independent

```python
from math import comb
def majority(p, n):
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))

for p in (0.7, 0.4):
    print(f"one call {p:.0%}: " + "  ".join(f"{n} votes {majority(p, n):.0%}" for n in (3, 9, 25)))
```

```output
one call 70%: 3 votes 78%  9 votes 90%  25 votes 98%
one call 40%: 3 votes 35%  9 votes 27%  25 votes 15%
```

Above 50% voting helps; below, it makes things **worse**. And copies of one model often share mistakes, so real gains are smaller than this formula.

```bench
id: sectioning-and-voting
title: Vote among calls
fallback: Change accuracy and the number of voters.
```

Sectioning also lets one call check safety while another does the work. Source: [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

## Practise

<details><summary>When can you not parallelise?</summary>
When one part needs another's result.
</details>

## Key terms

* **Sectioning:** splitting a task into independent parts.
