A single call answers from what it was given. An **agent** acts, looks at the result and decides what to do next, until the goal is met.

**You need:** [[Agents and Environments]] and [[PDA Loop]].

![A single call goes in and out once; an agent cycles between deciding, acting and observing.](_figures/loop.svg)

## One change

```python
def model(state):                                  # scripted: guess a number using feedback
    low, high = state["low"], state["high"]
    return (low + high) // 2

secret = 73
state = {"low": 1, "high": 100}
print("single call:", model(state), "- right or wrong, that is the answer")

for step in range(1, 8):
    guess = model(state)
    print(f"step {step}: guess {guess}")
    if guess == secret:
        break
    state["low" if guess < secret else "high"] = guess + 1 if guess < secret else guess - 1
```

```output
single call: 50 - right or wrong, that is the answer
step 1: guess 50
step 2: guess 75
step 3: guess 62
step 4: guess 68
step 5: guess 71
step 6: guess 73
```

The same "model" succeeds because each result feeds the next decision.

```bench
id: single-call-vs-loop
title: One shot or a loop
fallback: Step through a task done in one call and in a loop.
```

## What the loop costs

More calls, more time, more money, and errors that can build on each other. A loop also needs a way to **stop**.

## Practise

<details><summary>What three things must the loop have?</summary>
A way to act, a way to observe the result, and a stopping condition.
</details>

## Key terms

* **Agent loop:** decide, act, observe, repeat.
