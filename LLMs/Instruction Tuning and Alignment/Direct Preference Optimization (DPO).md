**DPO** learns from preference pairs **directly**, with no reward model and no sampling loop. It is an ordinary loss, derived from the RLHF objective.

**You need:** [[Reinforcement Learning from Human Feedback (RLHF)]].

## The idea in words

RLHF trains a judge, then trains the model against the judge. DPO notices that under the RLHF objective the judge's score can be written in terms of the model itself. So each preference pair can update the model directly: raise the probability of the chosen answer relative to where it started, and lower that of the rejected one.

## The derivation

The optimal RLHF policy is π* ∝ π_ref · e^{r/β}. Solve for the reward:

$$r(x,y) = \beta \log\frac{\pi^*(y \mid x)}{\pi_{\text{ref}}(y \mid x)} + \beta \log Z(x)$$

Put this into Bradley–Terry for a chosen answer y_w and a rejected one y_l. The unknown Z(x) appears in both and **cancels**:

$$\mathcal{L} = -\log \sigma\Big(\beta \Big[\log\frac{\pi(y_w)}{\pi_{\text{ref}}(y_w)} - \log\frac{\pi(y_l)}{\pi_{\text{ref}}(y_l)}\Big]\Big)$$

## Run it

Pairs drawn from the same hidden preference:

```python
import numpy as np
answers = ["helpful", "vague", "rude", "made up"]
reference = np.array([0.20, 0.40, 0.10, 0.30])       # the model after supervised fine-tuning
reward = np.array([2.0, 0.5, -1.0, -0.5])            # what a reward model thinks of each
beta = 1.0                                           # how strongly to stay near the reference

softmax = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()

rng = np.random.default_rng(0)
logits = np.log(reference)
for step in range(3000):
    i, j = rng.choice(4, (2, 256), p=reference)                       # two answers
    i_wins = rng.random(256) < 1 / (1 + np.exp(-(reward[i] - reward[j])))
    w, l = np.where(i_wins, i, j), np.where(i_wins, j, i)
    ratio = np.log(softmax(logits)) - np.log(reference)
    push = 1 - 1 / (1 + np.exp(-beta * (ratio[w] - ratio[l])))        # large when the model disagrees
    grad = np.zeros(4)
    np.add.at(grad, w, push)
    np.add.at(grad, l, -push)
    logits += 0.2 * beta * grad / 256

print("DPO:        ", dict(zip(answers, softmax(logits).round(2).tolist())))
print("RLHF optimum:", dict(zip(answers, softmax(np.log(reference) + reward / beta).round(2).tolist())))
```

```output
DPO:         {'helpful': 0.63, 'vague': 0.28, 'rude': 0.02, 'made up': 0.08}
RLHF optimum: {'helpful': 0.63, 'vague': 0.28, 'rude': 0.02, 'made up': 0.08}
```

Same destination, from stored comparisons alone.

```bench
id: dpo-preference-step
title: One preference at a time
fallback: Apply a preference and watch the two answers' probabilities move apart.
```

## Reading the result

The two distributions match, which the mathematics predicts when the preferences come from a consistent judge and there is enough data. Real preference data is noisy and covers little of what a model can say, so the two methods can differ in practice.

## In practice

Simpler and cheaper than PPO, but it learns only from the pairs collected, which may be far from what the current model writes. Source: [Rafailov and others, 2023](https://arxiv.org/abs/2305.18290).

## Practise

<details><summary>Why is the reference model still needed?</summary>
The loss measures change relative to it, which is what keeps the policy nearby.
</details>

## Key terms

* **Reference model:** the frozen starting model.
