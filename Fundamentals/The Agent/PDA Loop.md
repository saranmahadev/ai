The **perceive, decide, act loop** is how an agent operates. It senses the situation, chooses an action, carries it out, and then senses again, now seeing the result of what it just did. That return path, **feedback**, is what lets an imperfect agent succeed in an unpredictable world.

**You need:** [[Agents and Environments]].

## The three phases

| Phase | Question | Delivery robot | What can go wrong |
| --- | --- | --- | --- |
| Perceive | What is happening? | "Something is 40 cm ahead" | noisy or missing readings, misreading them |
| Decide | What should I do? | "A person: stop and wait" | a poor rule or model, too slow |
| Act | Do it | brake | wheels slip, the command arrives late |

A failure in any phase spoils the whole pass, and the symptom can look the same. A robot that drives into a door may not have seen it, may have decided the door was open, or may have tried to stop and skidded.

## Open loop and closed loop

An **open-loop** controller decides everything in advance and never looks: a toaster on a timer. A **closed-loop** controller keeps checking: a thermostat.

Here is a room that is heated toward 20 °C. The open-loop plan was worked out for a normal day: heat for 3 steps, then stop. Then someone leaves a window open, so the room loses heat faster.

```python
def simulate(controller, loss, steps=12, temp=16.0):
    history = []
    for t in range(steps):
        heating = controller(t, history[-1] if history else temp)
        temp += (2.0 if heating else 0.0) - loss
        history.append(temp)
    return history

def open_loop(t, measured):          # fixed schedule, ignores the sensor
    return t < 3

def closed_loop(t, measured):        # looks every time
    return measured < 20

for loss in (0.5, 1.0):
    print(f"heat loss {loss} per step")
    print("  open   end:", simulate(open_loop, loss)[-1])
    print("  closed end:", simulate(closed_loop, loss)[-1])
```

```output
heat loss 0.5 per step
  open   end: 16.0
  closed end: 20.0
heat loss 1.0 per step
  open   end: 10.0
  closed end: 20.0
```

The open-loop plan ends far from the target either way, and worse when conditions change. The closed loop was never told about the window. It simply keeps correcting what it sees.

## When the loop is slow: delay

Feedback only helps if it is fresh. Suppose the thermometer reports the temperature from a few steps ago. The controller keeps heating a room that is already warm, then keeps waiting in a room that is already cold.

```python
def delayed(lag, steps=40):
    temps, temp = [], 16.0
    for t in range(steps):
        seen = temps[t - 1 - lag] if t - 1 - lag >= 0 else 16.0
        temp += (2.0 if seen < 20 else 0.0) - 1.0
        temps.append(temp)
    return temps

for lag in (0, 2, 5):
    settled = delayed(lag)[10:]
    print(f"delay {lag}: swings between {min(settled)} and {max(settled)}")
```

```output
delay 0: swings between 19.0 and 20.0
delay 2: swings between 17.0 and 22.0
delay 5: swings between 14.0 and 25.0
```

![Temperature over time. With no delay it stays close to the 20 degree target; with a delay of five steps it swings widely above and below.](_figures/thermostat-delay.svg)

The rule is identical in all three runs. Only the age of the information changed. This is why self-driving systems care so much about how many milliseconds pass between a camera frame and the brakes, and why an assistant working from an out-of-date file can confidently do the wrong thing.

## Finding the failing phase

Debug the loop in order. Log what was perceived, then what was decided, then what actually happened. If the reading was right and the choice wrong, fix the decision; if the choice was right and the robot skidded, no smarter rule will help.

## Thinking before acting, or reacting at once

Early robots such as Stanford Research Institute's Shakey followed **sense, plan, act**: build a model of the room, plan a route through it, then drive. Planning was slow, and the room could change while it ran. In 1986 Rodney Brooks proposed the opposite, layers of simple reflexes such as *avoid obstacles* and *wander*, running at once with little internal model. Such **reactive** behaviour is quick and robust but cannot plan far.

Most current systems are **layered**: a fast reflex loop (stop before hitting something) runs many times for each pass of a slower **deliberative** loop (choose which corridor to take).

## Watch the loop run

```bench
id: pda-grid-loop
title: The perceive – decide – act loop
fallback: A small grid world with an agent, a wall and a goal. Each press of Step runs one phase (perceive, decide or act). Sliders add sensor noise and turn the agent's memory on or off.
```

**Try this**

1. Press **Step** repeatedly with no noise and name what happens in each phase.
2. Turn **Remember where it has been** off and run again. What happens at the wall?
3. Turn memory back on and raise the sensor noise to 30 or 40%. What does a bump tell you about the perception phase?

**What you should notice:** a bad perception produces a bad decision even when the decision rule is fine, and without memory a simple agent can repeat one mistake for ever.

## The same loop elsewhere

In reinforcement learning, an agent improves its decisions across many passes round the loop. In the [[Agents]] course, a language model reads text and tool results, decides, calls a tool, and reads what came back.

## Quick check

<details><summary>A robot sees a wall that is not there and refuses to move. Which phase failed?</summary>
Perception. The decision rule may be perfectly sensible; it was given wrong input.
</details>

<details><summary>Why did the delayed thermostat swing even though its rule was correct?</summary>
It acted on old readings, so it went on heating after the room had already warmed, and went on waiting after it had cooled.
</details>

## Key terms

* **Feedback:** information about the effect of past actions, used to choose the next one.
* **Open loop:** control that never checks the result.
* **Closed loop:** control that keeps measuring and correcting.
* **Reactive:** responding directly to percepts, with little or no planning.
