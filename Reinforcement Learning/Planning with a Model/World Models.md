Chess comes with its rules. Your kitchen does not. An agent that wants to plan there must first **learn** what its actions do. A learned simulator of this kind is called a **world model**, and it lets an agent practise in a dream.

**You need:** [[Learning from Imagined Experience]] and [[Variational Autoencoders]].

## Learn what happens next

Gather experience by any behaviour, even a clumsy one. Then train a model to answer: in this situation, if I do this, **what comes next?** That is ordinary supervised learning, and the answers are free, since each step shows what came after it.

Then plan, or learn a behaviour, inside the model. No robot gets broken.

## Dreams drift

There is a catch. To look 50 steps ahead, the model is fed its own predictions, again and again. Each small error becomes part of the next input.

We learn a model of a pendulum that gets random pushes. One version can only represent straight-line rules. The other may use curves, as the true physics does.

```python
import numpy as np
r = np.random.default_rng(0)

def pendulum(s, push):
    angle, speed = s
    speed = speed + 0.05 * (-9.8 * np.sin(angle) + push - 0.1 * speed)
    return np.array([angle + 0.05 * speed, speed])

inputs, changes = [], []
for _ in range(50):                                                     # 50 short recordings
    s = r.uniform([-1.5, -3], [1.5, 3])
    for _ in range(40):
        push = r.uniform(-2, 2)
        after = pendulum(s, push)
        inputs.append([*s, push]); changes.append(after - s + r.normal(0, 0.002, 2))
        s = after
inputs, changes = np.array(inputs), np.array(changes)

straight = lambda x: np.c_[np.ones(len(x)), x]
curved = lambda x: np.c_[straight(x), x[:, 0] ** 3, x[:, 0] ** 2, x[:, 0] * x[:, 1]]

print("error in the angle after            1      5     20     50    100 imagined steps")
for name, features in (("straight-line model", straight), ("curved model", curved)):
    weights = np.linalg.lstsq(features(inputs), changes, rcond=None)[0]
    errors = []
    for _ in range(100):
        real = dream = r.uniform([-1, -1], [1, 1])
        row = []
        for _ in range(100):
            push = r.uniform(-2, 2)
            dream = dream + (features(np.array([[*dream, push]])) @ weights)[0]      # fed with its own prediction
            real = pendulum(real, push)
            row.append(abs(dream[0] - real[0]))
        errors.append(row)
    print(f"{name:30}" + "".join(f"{np.mean(errors, axis=0)[i - 1]:7.3f}" for i in (1, 5, 20, 50, 100)))
```

```output
error in the angle after            1      5     20     50    100 imagined steps
straight-line model             0.001  0.017  0.033  0.205  0.318
curved model                    0.000  0.001  0.001  0.006  0.006
```

After one step the straight-line model looks excellent, off by about a thousandth. After 50 steps it is off by 0.2, and its dream has little to do with the real pendulum. A test on single steps would never have shown it.

So **judge a world model over the distance you will use it,** not one step at a time.

## How to live with it

* **Short dreams.** Start from a real situation, imagine 5 to 15 steps, and let a value estimate stand for what follows.
* **Plan again at every step.** Make a plan, take only its first step, look, and plan anew. Errors do not get time to grow.
* **Know when you do not know.** Train five models. Where they disagree, the dream is unreliable, and the plan should keep away.

The last guards against a nasty effect. A planner searches for the best result **inside the model**. If the model wrongly believes that one odd action makes the robot fly, the planner will find exactly that one. It does not stumble on the errors. It seeks them out.

## Do not predict every leaf

Predicting the next camera picture in full is wasteful. Most of it, such as leaves moving in the wind, has nothing to do with the task. So modern world models compress each picture into a short description first, and predict the **description**. [Ha and Schmidhuber](https://arxiv.org/abs/1803.10122) (2018) trained an agent entirely inside such a dream, and it could then drive in the real game.

[Dreamer](https://arxiv.org/abs/2301.04104) developed this over several versions. The third (2023), with one set of settings for over 150 different tasks, was the first to collect diamonds in Minecraft without human examples, which takes a long chain of steps.

## A word in fashion

"World model" now has several meanings. Video generators are called that when they respond to a user's controls. Some people ask if large language models have one inside. Ask each time: **does it predict the results of actions, and is it accurate enough over many steps to decide by?** Without that, it may be impressive, and it is not a model one can plan with.

## Practise

<details><summary>A model predicts the next second of traffic with 99% accuracy. Is it good enough to plan a minute ahead?</summary>
Not necessarily. Errors build up over 60 steps. Test it over a minute.
</details>

<details><summary>Why does planning at every step help, when the model stays the same?</summary>
Each new plan starts from the real situation, so the errors of earlier predictions are thrown away.
</details>

## Key terms

* **World model:** a learned predictor of what follows from an action.
* **Compounding error:** mistakes that grow because predictions are fed back in.
* **Model exploitation:** a planner finding and using the model's errors.
