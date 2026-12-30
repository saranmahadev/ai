Calls that do **not depend** on each other can run at once. Calls that do must wait.

**You need:** [[Parallelization: Sectioning and Voting]].

## Where the time goes

Most tool calls spend their time waiting: for a network, a database, another service. Waiting can overlap. Three calls of 0.1 s take about 0.3 s one after another and about 0.1 s together, the time of the slowest. It also saves model calls, because the model can request several tools in one turn and read all the results in the next.

## Measure it

```python
import asyncio, time

async def tool(name, seconds):
    await asyncio.sleep(seconds)                      # stands for a network call
    return name

async def main():
    t = time.perf_counter()
    for name in ("weather", "calendar", "email"):
        await tool(name, 0.1)
    one_by_one = time.perf_counter() - t
    t = time.perf_counter()
    await asyncio.gather(*(tool(n, 0.1) for n in ("weather", "calendar", "email")))
    together = time.perf_counter() - t
    print("sequential takes about 3 times as long:", round(one_by_one / together) == 3)

asyncio.run(main())
```

```output
sequential takes about 3 times as long: True
```

## What forces order

* One call needs another's **result** (find the user, then their orders).
* Both **write** the same thing (two edits of one file).
* A check must happen **before** an action.

Reads are usually safe in parallel. Be careful with writes: if one of three fails, what state is left?

## Deciding safely

Draw the dependencies, as in [[Goal Decomposition into Subtasks]]: anything with no arrow between them may run together. When writes must run in parallel, make sure they touch different things, or that the system detects the clash (a version number checked at write time). Plan for partial failure: with three bookings made at once and one refused, the agent needs a way to cancel or to finish the other two sensibly.

## Practise

<details><summary>"Check the balance and transfer money" — parallel?</summary>
No. The transfer depends on the check.
</details>

## Key terms

* **Race condition:** a result that depends on which operation happens to finish first.
