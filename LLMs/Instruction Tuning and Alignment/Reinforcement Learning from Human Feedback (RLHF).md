**RLHF** adjusts the model to produce answers the reward model scores highly, while staying close to where it started.

**You need:** [[Reward Modeling]].

![The policy writes answers, the reward model scores them, and the scores update the policy, with a pull towards the reference model.](_figures/rlhf.svg)

## Why not just keep fine-tuning

Supervised tuning needs someone to write the ideal answer. RLHF only needs a way to **judge** answers, and lets the model find better ones by trying.

## The objective

$$\max_\pi\; \mathbb{E}_{y \sim \pi}\big[r(x,y)\big] - \beta\, \mathrm{KL}\big(\pi \,\|\, \pi_{\text{ref}}\big)$$

The second term stops the model wandering into strange text that happens to fool the reward model. The best policy has a closed form:

$$\pi^*(y \mid x) \propto \pi_{\text{ref}}(y \mid x)\, e^{r(x,y)/\beta}$$

## Learn it by trial and error

```python
import numpy as np
answers = ["helpful", "vague", "rude", "made up"]
reference = np.array([0.20, 0.40, 0.10, 0.30])       # the model after supervised fine-tuning
reward = np.array([2.0, 0.5, -1.0, -0.5])            # what a reward model thinks of each
beta = 1.0                                           # how strongly to stay near the reference

softmax = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()

rng = np.random.default_rng(0)
logits = np.log(reference)
for step in range(4000):
    p = softmax(logits)
    y = rng.choice(4, 64, p=p)                                        # sample answers
    score = reward[y] - beta * np.log(p[y] / reference[y])            # reward minus the KL cost
    advantage = score - score.mean()                                  # better or worse than usual?
    grad = np.zeros(4)
    for i, a in zip(y, advantage):
        grad += a * (np.eye(4)[i] - p)
    logits += 0.05 * grad / 64

print("learned:    ", dict(zip(answers, softmax(logits).round(2).tolist())))
print("closed form:", dict(zip(answers, softmax(np.log(reference) + reward / beta).round(2).tolist())))
```

```output
learned:     {'helpful': 0.63, 'vague': 0.28, 'rude': 0.02, 'made up': 0.08}
closed form: {'helpful': 0.63, 'vague': 0.28, 'rude': 0.02, 'made up': 0.08}
```

Sampling and updating reaches the formula's answer.

```bench
id: rlhf-policy-gradient
title: Shift towards reward
fallback: Step the updates and watch probability move to highly rewarded answers.
```

## What β does

In the closed form, each answer's original probability is multiplied by e^(r/β). A large β makes that factor close to 1 for everything, so the model barely changes. A small β pushes nearly all probability onto the highest-scoring answer. In the run, "helpful" rises to 0.63 while "vague" keeps 0.28: the model shifts towards better answers without abandoning its starting distribution. An answer the reference never produces stays impossible, whatever its reward.

## When the reward is wrong

The optimiser trusts the reward completely. Suppose the reward model rates the invented answer highest, for example because it sounds confident.

```python
flawed = np.array([2.0, 0.5, -1.0, 3.0])          # the reward model now wrongly loves "made up"
for b in (4.0, 1.0, 0.25):
    best = softmax(np.log(reference) + flawed / b)
    print(f"beta {b:4}:", dict(zip(answers, best.round(2).tolist())))
```

```output
beta  4.0: {'helpful': 0.22, 'vague': 0.3, 'rude': 0.05, 'made up': 0.42}
beta  1.0: {'helpful': 0.18, 'vague': 0.08, 'rude': 0.0, 'made up': 0.73}
beta 0.25: {'helpful': 0.01, 'vague': 0.0, 'rude': 0.0, 'made up': 0.99}
```

The harder the model is allowed to chase reward, the more it concentrates on the mistake. A larger β limits the damage by keeping the model near where it started, at the price of also limiting the improvement. It does not repair the reward. Compare [[Reward Hacking and Sycophancy]].

## PPO

In practice the popular algorithm is PPO, which [[Proximal Policy Optimisation]] explains and runs ([paper](https://arxiv.org/abs/1707.06347)). It adds two safeguards: a **value model** that predicts the expected score (a better baseline than the batch average), and **clipping**, which ignores the gain from moving a probability more than about 20% in one update:

$$L = \mathbb{E}\big[\min\big(\rho A,\; \mathrm{clip}(\rho, 1-\epsilon, 1+\epsilon)\, A\big)\big], \qquad \rho = \frac{\pi_{\text{new}}(y)}{\pi_{\text{old}}(y)}$$

This recipe produced InstructGPT ([Ouyang and others, 2022](https://arxiv.org/abs/2203.02155)).

## Practise

<details><summary>What happens with β near zero?</summary>
The model concentrates on whatever the reward model likes most, including its mistakes.
</details>

## Key terms

* **Policy:** the language model, seen as choosing actions.
