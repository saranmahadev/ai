A single call answers from what it was given. An **agent** acts, looks at the result and decides what to do next, until the goal is met.

**You need:** [[Agents and Environments]] and [[PDA Loop]].

![A single call goes in and out once; an agent cycles between deciding, acting and observing.](_figures/loop.svg)

## Why one call is not enough

A language model produces its answer from what is in the prompt. If the task needs something that is not there, such as today's stock level or whether the code it just wrote actually runs, the model can only guess, and the guess reads as confidently as a fact. Nothing in a single call lets it find out and correct itself.

A loop changes what the model can know. It may ask for information, receive it, and decide again with more in front of it. The model is no better than before; its **inputs** are.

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

## Reading the run

The first guess, 50, is all a single call could give, and it is wrong. In the loop, each reply ("higher" or "lower") removes about half of the remaining numbers, so 100 possibilities are settled in at most seven steps. Two things made that work:

1. **The observation carried information.** Had the environment only said "wrong", the agent would have had to try numbers one by one.
2. **The state kept what was learned.** `low` and `high` are the agent's memory. Drop them and it repeats its first guess for ever.

Real agents follow the same two rules: tools should return informative results, and what has been learned must stay where the model can see it.

## What the loop costs

More calls, more time, more money, and errors that can build on each other. A loop also needs a way to **stop**.

## When a single call is the better design

Translation, summarising a supplied text or classifying a message need nothing from outside and have no step whose result changes the next. A loop would add cost and new ways to fail without adding knowledge. Ask: **is there something the model must find out or check before it can finish?** If not, do not build an agent.

## Practise

<details><summary>What three things must the loop have?</summary>
A way to act, a way to observe the result, and a stopping condition.
</details>

## Key terms

* **Agent loop:** decide, act, observe, repeat.
