**Open-loop:** carry out a plan without checking. **Closed-loop:** check after acting and correct.

**You need:** [[From a Single Call to a Loop]].

## The idea comes from control

A toaster with a timer is open-loop: it heats for two minutes whatever the bread looks like. A thermostat is closed-loop: it measures the room and switches the heater according to the gap between what it wants and what it sees. Closing the loop needs three things: a **target**, a **measurement** of where you are, and an action that depends on the difference.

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

## Why the errors differ

In the open-loop line, every slip is added to all the earlier ones. The slips here lean backwards (their average is −0.1), so after 20 steps the robot is about 2 units short and would fall further behind for ever. The closed-loop robot aims from its actual position, so an old slip is corrected at the next step and only the latest one remains.

Feedback is only as good as the measurement. If the position sensor itself reads 2 units high, the closed-loop robot settles 2 units from the target and reports success. For an agent, a tool that returns "done" without doing anything is that broken sensor.

## For agents

Observations must be **real**: a test result, a file, an API reply. An agent that reports success without looking is open-loop with confident prose.

## When open-loop is fine

Checking costs a step each time. Skip it when the action almost never fails and a failure would be obvious later anyway, such as adding a line to a draft. Check when the action can fail silently, cannot be undone, or is something later steps depend on.

## Practise

<details><summary>What is the closed-loop signal for a coding agent?</summary>
Running the code and its tests.
</details>

## Key terms

* **Feedback:** information about the effect of an action.
