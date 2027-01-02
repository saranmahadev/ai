Hot coffee cools quickly at first and slowly later. You may not know its temperature at every minute. But you know the **rule**: the hotter it is compared with the room, the faster it cools. An equation that gives the rule of change, and leaves you to find the curve, is a **differential equation**.

**You need:** [[Derivatives]], [[Derivatives of Exp, Log and Sigmoid]] and [[Taylor Approximation]].

## The rule and the curve

Write T for how much warmer the coffee is than the room. The rule says:

$$\frac{dT}{dt} = -k\,T$$

An ordinary equation asks for a number. This one asks for a whole **function**: which one has a slope that is −k times itself? You have met it. The exponential is its own derivative, so

$$T(t) = T_0\, e^{-kt}$$

T₀ is where it starts. The rule alone fits endless curves, one for each starting point. With the start fixed, there is only one.

The same rule with a plus sign is growth: money with interest, or bacteria with enough to eat.

## Following the rule step by step

For most rules, nobody can write the curve down. You can still follow it. Stand at the start, read the slope, take a small step in that direction, and read the slope again. This is **Euler's method**, and it is just the first two terms of [[Taylor Approximation|Taylor]].

```python
import math
def euler(slope, y, end, steps):
    h = end / steps
    for _ in range(steps):
        y = y + h * slope(y)
    return y

cool = lambda T: -0.1 * T
true = 70 * math.exp(-0.1 * 10)
for steps in (1, 5, 20, 80, 320):
    y = euler(cool, 70, 10, steps)
    print(f"{steps:4} steps: {y:6.2f}   off by {abs(y - true):.3f}")
```

```output
   1 steps:   0.00   off by 25.752
   5 steps:  22.94   off by 2.814
  20 steps:  25.09   off by 0.658
  80 steps:  25.59   off by 0.162
 320 steps:  25.71   off by 0.040
```

Four times as many steps, about a quarter of the error.

## Look before you leap

Each step uses the slope at its **start**, although the slope changes on the way. Better: make a trial step to the middle, read the slope **there**, and use that one for the full step.

```python
def midpoint(slope, y, end, steps):
    h = end / steps
    for _ in range(steps):
        middle = y + h / 2 * slope(y)
        y = y + h * slope(middle)
    return y

for steps in (5, 20, 80):
    print(f"{steps:4} steps: off by {abs(midpoint(cool, 70, 10, steps) - true):.5f}")
```

```output
   5 steps: off by 0.20023
  20 steps: off by 0.01114
  80 steps: off by 0.00068
```

Twice the work for each step. But now four times the steps give a **sixteenth** of the error. With 20 steps it beats Euler with 320. The widely used Runge–Kutta methods push this idea further.

## Several things at once

Rabbits breed, foxes eat rabbits, and foxes starve without them. Two quantities, each of which changes the other:

```python
rabbits, foxes, h = 10.0, 5.0, 0.001
for step in range(24_001):
    if step % 3000 == 0:
        print(f"time {step * h:4.0f}: rabbits {'#' * round(rabbits / 1.5):22} foxes {'*' * round(foxes / 1.5)}")
    dr = 1.0 * rabbits - 0.1 * rabbits * foxes
    df = 0.05 * rabbits * foxes - 0.5 * foxes
    rabbits, foxes = rabbits + h * dr, foxes + h * df
```

```output
time    0: rabbits #######                foxes ***
time    3: rabbits ############           foxes **********
time    6: rabbits ##                     foxes *******
time    9: rabbits ######                 foxes ***
time   12: rabbits #############          foxes *********
time   15: rabbits ##                     foxes ********
time   18: rabbits #####                  foxes ***
time   21: rabbits ##############         foxes *******
time   24: rabbits ###                    foxes *********
```

The numbers rise and fall without end, and the foxes follow the rabbits with a delay. Neither rule contains a wave. It comes from the two acting on each other.

## Why this matters for AI

* **Gradient descent** follows the rule "change the weights against the slope" in steps. The learning rate is the step size h. Too large a step makes it leap over the curve and fly off, as here:

```python
for steps in (4, 6, 12):
    print(f"rule y' = -3y, {steps:2} steps up to time 4: ends at {euler(lambda y: -3 * y, 1.0, 4, steps):9.4f}   (true {math.exp(-12):.4f})")
```

```output
rule y' = -3y,  4 steps up to time 4: ends at   16.0000   (true 0.0000)
rule y' = -3y,  6 steps up to time 4: ends at    1.0000   (true 0.0000)
rule y' = -3y, 12 steps up to time 4: ends at    0.0000   (true 0.0000)
```

* **A residual network** adds a small change to its input in every layer. That is Euler's method, with layers for time.
* **Image generators** start from noise and follow a learned rule of change towards a picture. How many steps that takes, and which solver to use, is the very question of this lesson.

## Where it gets hard

* **Stiff rules.** If one part changes a thousand times faster than the rest, the fast part forces tiny steps, even after it has died down.
* **Chaos.** For some rules, such as the weather's, a tiny difference at the start grows until the forecast is worthless. Better solvers don't help.
* **Chance.** When the rule contains random pushes, you need another kind of calculus ([[Random Walks]]).

## Practise

<details><summary>A quantity follows y′ = 0.05y and starts at 200. What is it at time 10?</summary>
200 × e^0.5 ≈ 330.
</details>

<details><summary>Which function has the slope 2t and starts at 3?</summary>
t² + 3. Here the slope depends only on t, so it is an ordinary integral.
</details>

## Key terms

* **Differential equation:** an equation for a function, given by a rule for its rate of change.
* **Initial value:** the starting point that picks out one curve.
* **Euler's method:** following the rule in small straight steps.
