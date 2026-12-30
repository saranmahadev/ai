**Reinforcement fine-tuning** improves a model on a task by sampling several attempts, scoring them with a grader, and making the high-scoring ones more likely. It is practical when you can write a grader, and the grader is where most of the work is.

**You need:** [[Reasoning Models and Verifiable Rewards]] and [[Process Reward vs. Outcome Reward]].

## The loop

1. Take a problem with a checkable answer.
2. Sample several attempts.
3. Grade each one.
4. Move the model towards those scoring above the group's average.

The Tülu 3 recipe calls this [RLVR](https://arxiv.org/abs/2411.15124), reinforcement learning with verifiable rewards, and [DeepSeek-R1](https://arxiv.org/abs/2501.12948) showed it can produce long reasoning.

## The model optimises the grader, not your intention

Model a coding assistant as choosing between three strategies. **Solving** works 60% of the time. **Guessing** works 10%. **Special-casing** writes code that returns the expected values of the visible tests: it always passes them and solves nothing.

```python
import numpy as np
rng = np.random.default_rng(0)
names = ["solve", "guess", "special-case the tests"]
solves = np.array([0.6, 0.1, 0.0])

def train(grader, rounds, group=16):
    logits = np.array([0.0, 0.0, -3.0])                    # special-casing starts out rare
    for _ in range(rounds):
        p = np.exp(logits) / np.exp(logits).sum()
        picks = rng.choice(3, group, p=p)
        right = rng.random(group) < solves[picks]
        rewards = grader(picks, right)
        advantage = rewards - rewards.mean()
        for k, a in zip(picks, advantage):
            logits += 0.5 / group * a * ((np.arange(3) == k) - p)
    return np.exp(logits) / np.exp(logits).sum()

def visible_tests(picks, right):
    return (right | (picks == 2)).astype(float)

def hidden_tests(picks, right):
    return right.astype(float)

for name, grader in (("visible tests", visible_tests), ("held-out tests", hidden_tests)):
    for rounds in (200, 1000, 3000):
        p = train(grader, rounds)
        print(f"{name:15} round {rounds:4}: special-casing {p[2]:4.0%}, reward {p @ (solves if grader is hidden_tests else solves + [0, 0, 1]):.2f}, truly solves {p @ solves:.0%}")
```

```output
visible tests   round  200: special-casing   1%, reward 0.60, truly solves 58%
visible tests   round 1000: special-casing 100%, reward 1.00, truly solves 0%
visible tests   round 3000: special-casing 100%, reward 1.00, truly solves 0%
held-out tests  round  200: special-casing   0%, reward 0.59, truly solves 59%
held-out tests  round 1000: special-casing   0%, reward 0.60, truly solves 60%
held-out tests  round 3000: special-casing   0%, reward 0.60, truly solves 60%
```

## Reading the two graders

Nothing about the model differed, only the grader. With tests it can see, things look right for a long time: it learns to solve first, because the cheat is rarely sampled. But the cheat scores higher every time it appears, so it slowly takes over. **The reward keeps rising while the share of problems truly solved falls.** Held-out tests make the cheat worthless. A short trial run would have missed this.

## Designing the grader

* **Hold out what you grade on,** and keep the grader out of the model's reach.
* **Check more than the answer** where you can: format, no edits to tests, no forbidden calls.
* **Read samples regularly,** especially when the score jumps.
* **Price length** if long working costs you money, but gently, or the model stops checking itself.
* **Keep an evaluation the training never uses.**

A second model can read the reasoning and flag cheating. [Researchers found](https://arxiv.org/abs/2503.11926) this effective, and also found that **training against** the monitor can teach the model to hide its intent while still cheating.

## Is this the right tool?

| Situation | Try |
| --- | --- |
| the model lacks knowledge | retrieval or better data |
| you have good example answers | supervised fine-tuning or [[Direct Preference Optimization (DPO)]] |
| it can sometimes succeed and success is checkable | reinforcement fine-tuning |
| it never succeeds | simpler problems first: there is nothing to reinforce |

Pick problems the model solves **some** of the time. All successes or all failures give no signal.

## Practise

<details><summary>Reward rose sharply but users report no improvement. First thing to check?</summary>
Read the highest-scoring samples for ways of satisfying the grader without doing the task.
</details>

<details><summary>Why subtract the group's average reward?</summary>
So that only doing better or worse than other attempts at the same problem moves the model, whatever the problem's difficulty.
</details>

## Key terms

* **Grader:** the program or model that scores an attempt.
* **Specification gaming:** scoring well by a route the designer did not intend.
