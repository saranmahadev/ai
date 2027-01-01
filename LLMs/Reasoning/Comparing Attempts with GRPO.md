A reward of 1 for a right answer says little by itself. Was the question easy or hard? **GRPO** answers by letting the model try the same question several times, and comparing the attempts **with each other**.

**You need:** [[Reasoning Models and Verifiable Rewards]] and [[Reinforcement Learning and Language Models]].

## Better than expected

Reinforcement learning works best when an action is judged against what was to be expected. A right answer to a question you always get right teaches nothing. A right answer to one you usually miss is precious.

[[Proximal Policy Optimisation]] gets that expectation from a second network, trained to predict the score. For a large language model that is a second huge network in memory, and its guesses about a half-finished proof are poor.

**Group Relative Policy Optimisation** drops it. Sample a group of attempts at one question, and use the group's own average as the expectation ([Shao and others, 2024](https://arxiv.org/abs/2402.03300)).

## The score of one attempt

$$A_i = \frac{r_i - \text{mean}(r)}{\text{std}(r)}$$

```python
import numpy as np
def advantage(r):
    r = np.array(r, float)
    return (r - r.mean()) / (r.std() + 1e-6)

for name, r in (("2 of 8 right", [1, 0, 0, 1, 0, 0, 0, 0]), ("7 of 8 right", [1, 1, 1, 0, 1, 1, 1, 1]),
                ("all right", [1] * 8), ("none right", [0] * 8)):
    print(f"{name:13}", advantage(r).round(2))
```

```output
2 of 8 right  [ 1.73 -0.58 -0.58  1.73 -0.58 -0.58 -0.58 -0.58]
7 of 8 right  [ 0.38  0.38  0.38 -2.65  0.38  0.38  0.38  0.38]
all right     [0. 0. 0. 0. 0. 0. 0. 0.]
none right    [0. 0. 0. 0. 0. 0. 0. 0.]
```

Every token of an attempt then gets that attempt's score: make these tokens more likely if it is positive, less likely if it is negative. The limit on the size of each step is taken over from PPO.

## Reading the scores

* **Two of eight right:** the rare successes are pushed up hard, the failures down a little.
* **Seven of eight right:** the picture turns round. The one failure is pushed down hard.
* **All or none right:** nothing at all. Those eight attempts were paid for and taught nothing.

So questions must be of the **right difficulty** for the model as it is now.

## Watch three questions at once

A miniature model has five possible answers to each question, and only one is right. It starts out very sure of a wrong answer, undecided, or nearly right.

```python
rng = np.random.default_rng(0)
softmax = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()
start = {"hopeless": [-7, 2, 0, 0, 0], "within reach": [0, 1, 0, 0, 0], "easy": [4, 0, 0, 0, 0]}   # answer 0 is right
for name, z in start.items():
    z = np.array(z, float); line = []; useful = 0
    for step in range(301):
        p = softmax(z)
        if step in (0, 50, 300):
            line.append(f"{p[0]:.2f}")
        tries = rng.choice(5, size=8, p=p)
        a = advantage(tries == 0)
        useful += a.std() > 0
        for t, score in zip(tries, a):
            z += 0.05 * score * (np.eye(5)[t] - p) / 8
    print(f"{name:13} chance of the right answer after 0, 50, 300 steps: {line}   groups with a signal: {useful} of 301")
```

```output
hopeless      chance of the right answer after 0, 50, 300 steps: ['0.00', '0.00', '0.00']   groups with a signal: 0 of 301
within reach  chance of the right answer after 0, 50, 300 steps: ['0.15', '0.37', '0.96']   groups with a signal: 191 of 301
easy          chance of the right answer after 0, 50, 300 steps: ['0.93', '0.95', '0.98']   groups with a signal: 73 of 301
```

The hopeless question never improves. The right answer does not turn up even once, so there is nothing to reinforce, however long you train. Reinforcement learning makes a model better at what it can **sometimes** do.

## Choices that matter

* **Group size.** More attempts give a steadier average, and make a lucky success on a hard question more likely. They also cost more. Generating attempts is the larger part of the bill.
* **Skip silent groups.** Draw new questions until every group in the batch contains both successes and failures, as in DAPO ([Yu and others, 2025](https://arxiv.org/abs/2503.14476)).
* **Dividing by the spread is open to question.** It gives extra weight to questions that are nearly always or nearly never solved. Liu and others ([2025](https://arxiv.org/abs/2503.20783)) describe this bias and suggest leaving the division out.

## Where it does not fit

When each question can be tried only once, as in a real conversation, there is no group. When rewards are fine-grained, such as the quality of an essay, the comparison still works, but it is only as good as the judge ([[Reward Hacking and Sycophancy]]).

## Practise

<details><summary>All eight attempts are wrong, but three came close. What does GRPO learn with a reward of 0 or 1?</summary>
Nothing. If closeness can be measured reliably, give partial marks, so that the attempts differ.
</details>

<details><summary>Why is the average of the group a fair expectation?</summary>
All attempts come from the same model and the same question. Their average is an estimate of how well this model does on this question now.
</details>

## Key terms

* **GRPO:** reinforcement learning that scores each attempt against others at the same question.
* **Advantage:** how much better a result was than expected.
