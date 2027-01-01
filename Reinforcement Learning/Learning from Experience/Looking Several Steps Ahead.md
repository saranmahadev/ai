Learning from the very next guess is quick but spreads news slowly. Waiting for the end is honest but noisy. Nothing forces you to choose: take a few real rewards, **then** use a guess.

**You need:** [[Temporal-Difference Learning]].

## The dial

With n steps, add up the next n rewards as they really came and close with the estimate for where you are then:

$$G^{(n)} = r_1 + \gamma r_2 + \dots + \gamma^{n-1} r_n + \gamma^n V(s_n)$$

n = 1 is ordinary temporal-difference learning. A very large n is waiting for the end. Between them, one dial.

Suppose the prize is ten steps away and you have just found it for the first time. With n = 1, only the last square learns. With n = 5, the last five do.

## Where is the best place?

A longer corridor this time, 19 squares, with −1 at the left door and +1 at the right. Each setting gets only ten walks. For each n we try several step sizes and keep the best one.

```python
import numpy as np
N = 19
true = np.arange(-9, 10) / 10

def average_error(n, alpha, walks=10, repeats=25):
    errors = []
    for seed in range(repeats):
        r, V = np.random.default_rng(seed), np.zeros(N)
        for _ in range(walks):
            s, path = 9, [9]
            while 0 <= s < N:
                s += 1 if r.random() < 0.5 else -1
                path.append(s)
            outcome, length = (1.0 if s == N else -1.0), len(path) - 1
            for t in range(length):
                target = outcome if t + n >= length else V[path[t + n]]        # there is no reward before the end
                V[path[t]] += alpha * (target - V[path[t]])
            errors.append(np.sqrt(np.mean((V - true) ** 2)))
    return np.mean(errors)

for n in (1, 2, 4, 8, 16, 64):
    error, alpha = min((average_error(n, a), a) for a in (0.05, 0.1, 0.2, 0.4, 0.8))
    print(f"{n:2} steps: error {error:.3f} (best α = {alpha})")
```

```output
 1 steps: error 0.344 (best α = 0.8)
 2 steps: error 0.311 (best α = 0.4)
 4 steps: error 0.261 (best α = 0.4)
 8 steps: error 0.279 (best α = 0.2)
16 steps: error 0.320 (best α = 0.1)
64 steps: error 0.412 (best α = 0.05)
```

The best is in the **middle**, at about four steps here. Both ends are clearly worse. Look also at the best step size: the further ahead you look, the noisier the target and the smaller the steps have to be.

## Using all of them at once

Why pick one n? You can average over all of them, giving each further step a little less weight. The weight is a number λ between 0 and 1: λ = 0 is one step, λ = 1 the whole story, and values around 0.9 to 0.95 are common.

This looks expensive, and is not. Keep a running note of how recently each situation was visited, a fading **trace**. When a surprise comes, share it among all of them by the strength of their trace. One step of work, and news travels back at once.

The same average reappears in modern methods as **generalised advantage estimation** ([[Actor-Critic Methods]]), where λ = 0.95 is the usual setting.

## What to choose

* Rewards **rare and far away**: look further ahead.
* Much **randomness** in the world: shorter.
* Poor **guesses**, as at the beginning or with a weak network: further, as you should not lean on them.

Three to five steps is a good first try. When [a study](https://arxiv.org/abs/1710.02298) (2017) took apart a strong game-playing system to see which of its six improvements mattered most, looking three steps ahead was among the improvements that hurt most to remove.

One warning. With several steps, the rewards in between came from what you **did** then. If that was exploring, or an old policy, they describe that behaviour and not the one you are learning about. For off-policy methods a large n therefore brings in an error that one step does not have.

## Practise

<details><summary>Rewards 0, 0, 3 follow, then you are in a state worth 10. With γ = 1, what is the 3-step target?</summary>
0 + 0 + 3 + 10 = 13.
</details>

<details><summary>Why does a larger n call for a smaller step size?</summary>
More real, random rewards go into each target, so each is noisier. Small steps average the noise away.
</details>

## Key terms

* **n-step return:** n real rewards followed by an estimate.
* **Eligibility trace:** a fading record of recent visits, used to share out each surprise.
