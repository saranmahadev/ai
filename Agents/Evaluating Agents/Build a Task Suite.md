A small evaluation you can run after every change: tasks, a fresh world for each, state checks and repeated trials.

**You need:** [[Agent Benchmarks and Task Suites]] and [[Success-Rate Metrics and Their Blind Spots]].

## Three decisions that make it trustworthy

**A fresh copy of the world** for every trial, so runs cannot help or hurt each other. **Comparison of the whole state**, so unwanted changes fail the task. **Many trials**, because a single run of a variable agent tells you little.

## The harness

The agent is a deliberately flaky script, seeded so the run repeats:

```python
import random, copy
WORLD = {"order-7": "active", "order-8": "active", "refunds": []}

def agent(task, world, rng):                       # replace with your real agent
    target = task["order"]
    if rng.random() < 0.2:                         # sometimes picks the wrong order
        target = "order-8" if target == "order-7" else "order-7"
    world[target] = "cancelled"
    if task.get("refund") and rng.random() < 0.9:  # sometimes forgets the refund
        world["refunds"].append(target)

TASKS = [{"name": "cancel 7", "order": "order-7", "expect": {"order-7": "cancelled", "order-8": "active", "refunds": []}},
         {"name": "cancel and refund 8", "order": "order-8", "refund": True,
          "expect": {"order-7": "active", "order-8": "cancelled", "refunds": ["order-8"]}}]

def evaluate(trials=50, seed=0):
    rng = random.Random(seed)
    for task in TASKS:
        passed = 0
        for _ in range(trials):
            world = copy.deepcopy(WORLD)           # a fresh world every time
            agent(task, world, rng)
            passed += world == task["expect"]      # the whole state, so side effects count
        rate = passed / trials
        print(f"{task['name']:22} pass {rate:.0%}   estimated all of 4 tries {rate ** 4:.0%}")

evaluate()
```

```output
cancel 7               pass 92%   estimated all of 4 tries 72%
cancel and refund 8    pass 66%   estimated all of 4 tries 19%
```

## Reading the results

The simple task passes about 92% of the time and the two-step task 66%, although the only extra fault is forgetting the refund one time in ten. It also shows the order mistake, which happens in both. The estimated chance of four successes in a row for the second task is below one in five.

The script's error rates are 20% and 10%, so the true pass rates are 80% and 72%. Fifty trials gave 92% and 66%: that is the size of the noise at this sample size. Do not report a small difference between two agents from so few runs; see [[How Much to Trust a Test Score]].

## Make it yours

Start with 20 tasks from real use, including ones that should be **refused**. Add every production failure as a new task. Record cost and steps per task.

## Practise

<details><summary>Why reset the world between trials?</summary>
Otherwise one run's changes decide the next run's result.
</details>

## Key terms

* **Harness:** the code that runs tasks and grades them.
