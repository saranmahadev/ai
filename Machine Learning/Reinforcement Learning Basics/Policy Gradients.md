Instead of learning values, adjust the **policy** itself: make actions that paid well more likely.

**You need:** [[Q-Learning]], [[Gradient Descent]] and [[Softmax and Cross-Entropy in Practice]].

## The rule

Give the policy parameters θ. Then (Williams, 1992, **REINFORCE**):

$$\nabla_\theta E[G] = E\big[(G - b)\,\nabla_\theta \ln \pi_\theta(a|s)\big]$$

It follows from ∇π = π∇ln π. The **baseline** b changes nothing on average and can cut the noise greatly.

## Why a baseline helps

If every outcome earns something positive, every action is encouraged, only by different amounts. Subtracting the average turns that into "do more of what was better than usual and less of what was worse".

## Three arms

For a softmax policy, ∇ln π(a) is one-hot(a) − π.

```python
import numpy as np
means = np.array([10.0, 10.5, 11.0])

def train(baseline, seed, steps=1000, rate=0.05):
    r = np.random.default_rng(seed)
    theta, average = np.zeros(3), 0.0
    for t in range(1, steps + 1):
        p = np.exp(theta) / np.exp(theta).sum()
        a = r.choice(3, p=p)
        reward = r.normal(means[a], 1)
        average += (reward - average) / t
        grad = -p
        grad[a] += 1
        theta += rate * (reward - (average if baseline else 0)) * grad
    return p[2]

for baseline in (False, True):
    final = [train(baseline, s) for s in range(40)]
    print(f"baseline {str(baseline):5}: probability of best arm {np.mean(final):.2f}   runs that failed {sum(f < 0.5 for f in final)} of 40")
```

```output
baseline False: probability of best arm 0.55   runs that failed 18 of 40
baseline True : probability of best arm 0.97   runs that failed 0 of 40
```

Without a baseline every reward is positive, so whatever was tried gets pushed up, and many runs settle on a poor arm.

```bench
id: policy-gradient
title: Nudge the policy
fallback: Change the learning rate and baseline and watch action probabilities.
```

## Further

**Actor–critic** methods learn a value function as the baseline. **PPO** (Schulman and others, [2017](https://arxiv.org/abs/1707.06347)) limits how far each update moves the policy; it has been widely used, including in tuning language models with human feedback ([[LLMs]]).

## Practise

<details><summary>Can policy gradients handle continuous actions?</summary>
Yes: the policy can output the mean and spread of a distribution.
</details>

## Key terms

* **Baseline:** a reference subtracted from the return.
