**Open-loop:** carry out a plan without checking. **Closed-loop:** check after acting and correct.

**You need:** [[From a Single Call to a Loop]].

## Drift

A robot tries to move 1 unit per step, but each move is slightly off:

```python
import random
random.seed(1)
open_pos, closed_pos = 0.0, 0.0
for step in range(1, 21):
    slip = random.gauss(-0.1, 0.1)
    open_pos += 1 + slip                                   # never looks
    closed_pos += (step - closed_pos) + slip               # aims from where it actually is
    if step in (1, 5, 20):
        print(f"step {step:2}: target {step:2}   open-loop {open_pos:5.1f}   closed-loop {closed_pos:5.1f}")
```

```output
step  1: target  1   open-loop   1.0   closed-loop   1.0
step  5: target  5   open-loop   4.6   closed-loop   4.8
step 20: target 20   open-loop  18.0   closed-loop  19.9
```

Open-loop errors **accumulate**. Closed-loop errors stay one step big.

```bench
id: open-vs-closed-loop
title: With and without checking
fallback: Change the noise and compare where each ends up.
```

## For agents

Observations must be **real**: a test result, a file, an API reply. An agent that reports success without looking is open-loop with confident prose.

## Practise

<details><summary>What is the closed-loop signal for a coding agent?</summary>
Running the code and its tests.
</details>

## Key terms

* **Feedback:** information about the effect of an action.
