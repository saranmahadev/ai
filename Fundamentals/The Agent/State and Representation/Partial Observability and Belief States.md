When an agent cannot see the true state, it can keep a **belief state**: a probability for each way the world might be. It updates these probabilities as evidence arrives and as time passes, and decides using the probabilities, not a guess.

**You need:** [[State and Representation]] and [[Goals, Utility and Rationality]].

## The problem

The robot reaches a door it cannot see clearly. The door is either **open** or **closed**, and the distance sensor is imperfect:

* if the door is open, the sensor says "open" 80% of the time;
* if the door is closed, the sensor still says "open" 30% of the time.

Writing down "the door is open" throws away the doubt. Writing down "probably open, 73%" keeps it.

## Updating on evidence

Start with no idea: 50% open. The sensor says "open". Weigh each possibility by how likely it was to produce that reading, then rescale so the two add to 100%. This is **Bayes' rule**, treated fully in the Math course.

| | open | closed |
| --- | --- | --- |
| belief before | 0.50 | 0.50 |
| chance of reading "open" | 0.80 | 0.30 |
| product | 0.40 | 0.15 |
| rescaled (divide by 0.55) | **0.73** | **0.27** |

In code, with two more readings:

```python
P_OPEN_READING = {"open": 0.8, "closed": 0.3}

def update(belief_open, reading):
    like_open = P_OPEN_READING["open"] if reading == "open" else 1 - P_OPEN_READING["open"]
    like_closed = P_OPEN_READING["closed"] if reading == "open" else 1 - P_OPEN_READING["closed"]
    a, b = belief_open * like_open, (1 - belief_open) * like_closed
    return a / (a + b)

belief = 0.5
for reading in ["open", "open", "closed"]:
    belief = update(belief, reading)
    print(f"sensor says {reading:6} -> belief the door is open: {belief:.2f}")
```

```output
sensor says open   -> belief the door is open: 0.73
sensor says open   -> belief the door is open: 0.88
sensor says closed -> belief the door is open: 0.67
```

![Bars showing the belief that the door is open: 50 percent at the start, then 73, 88 and 67 percent after the three readings.](_figures/belief-update.svg)

Two agreeing readings build confidence. One disagreeing reading lowers it without wiping it out. This assumes the sensor's errors are independent from one reading to the next; a sensor that is stuck would make the robot far too sure.

## Why the second reading counts again

Each reading multiplies the odds by the same kind of factor. "Open" is 0.8/0.3, about 2.7 times likelier from an open door, so it raises the odds 2.7-fold. "Closed" multiplies them by 0.2/0.7, about 0.29, which undoes a little more than one "open".

## Accounting for time

Doors move. If the robot looks away, its knowledge should fade. Say that between steps an open door is closed with probability 0.1, and a closed one opened with probability 0.1:

```python
def predict(belief_open, change=0.1):
    return belief_open * (1 - change) + (1 - belief_open) * change

belief = 0.88
for step in range(1, 16):
    belief = predict(belief)
    if step in (1, 5, 15):
        print(f"{step:2} steps without looking: {belief:.2f}")
```

```output
 1 steps without looking: 0.80
 5 steps without looking: 0.62
15 steps without looking: 0.51
```

The belief drifts back towards 50%, which means "I no longer know". Alternating **predict** (time passes) and **update** (a reading arrives) is a **Bayes filter**. Its relatives, such as the Kalman filter and particle filters, are how robots and phones estimate where they are.

## Deciding with a belief

Going through the door takes 10 s if it is open. If it is closed, the robot bumps it and goes the long way, 35 s in total. Going the long way from the start takes 20 s. The expected time for trying the door is `10p + 35(1 − p)`, which beats 20 only when `p` is above 0.6.

```python
for p in (0.50, 0.67, 0.88):
    through = 10 * p + 35 * (1 - p)
    print(f"belief {p:.2f}: door route {through:.1f} s ->", "try the door" if through < 20 else "go the long way")
```

```output
belief 0.50: door route 22.5 s -> go the long way
belief 0.67: door route 18.2 s -> try the door
belief 0.88: door route 13.0 s -> try the door
```

The robot never needs to declare the door open or closed. It needs only to know whether it is open *enough* to be worth trying.

## The general idea

Choosing actions well when the state is hidden is studied as the **partially observable Markov decision process** (POMDP). Its key insight, set out by Kaelbling, Littman and Cassandra in *Planning and acting in partially observable stochastic domains* (1998), is that the belief state can be treated as the state. Solving such problems exactly is very expensive, so practical systems approximate. A language-model agent faces the same issue: it has not seen the whole codebase, and a good one checks before assuming.

## Quick check

<details><summary>The belief is 0.5 and the sensor says "closed". What is the new belief that the door is open?</summary>
(0.5 × 0.2) / (0.5 × 0.2 + 0.5 × 0.7) = 0.10 / 0.45 ≈ 0.22.
</details>

<details><summary>Why is a sensor that is stuck on "open" dangerous for this method?</summary>
The update treats each reading as fresh, independent evidence, so repeated identical errors push the belief towards certainty.
</details>

## Key terms

* **Partial observability:** the sensors do not reveal the whole state.
* **Belief state:** a probability for each possible state.
* **Bayes filter:** alternately predicting how the state may have changed and updating on new readings.
