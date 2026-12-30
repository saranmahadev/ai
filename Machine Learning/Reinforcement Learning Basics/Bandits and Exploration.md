Several slot machines, each paying at an unknown rate. Pull the one that looks best, or try another in case you are wrong? This is **exploration against exploitation** with everything else stripped away.

**You need:** [[Rewards, States and Policies]], [[Law of Large Numbers]] and [[Expectation]].

## The restaurant choice

Go to the best place you know, or try a new one that might be better? Always the first and you may never find it; always the second and you eat many poor meals. Good strategies explore most where they know least.

## Three strategies

* **ε-greedy:** usually the best so far, with probability ε a random one.
* **UCB** (Auer and others, 2002): best average plus a bonus for being little tried.
* **Thompson sampling** (1933): sample a plausible rate for each arm from your beliefs and pull the winner.

```python
import numpy as np
rates = np.array([0.45, 0.55, 0.60])

def play(choose, steps=2000, seed=0):
    r = np.random.default_rng(seed)
    n, wins = np.zeros(3), np.zeros(3)
    regret = 0.0
    for t in range(1, steps + 1):
        a = choose(r, n, wins, t)
        wins[a] += r.random() < rates[a]
        n[a] += 1
        regret += rates.max() - rates[a]
    return regret

def greedy(eps):
    return lambda r, n, w, t: int(r.integers(3)) if r.random() < eps else int(np.argmax(w / np.maximum(n, 1)))

strategies = {
    "greedy": greedy(0.0),
    "ε = 0.1": greedy(0.1),
    "UCB": lambda r, n, w, t: int(np.argmin(n)) if n.min() == 0 else int(np.argmax(w / n + np.sqrt(2 * np.log(t) / n))),
    "Thompson": lambda r, n, w, t: int(np.argmax(r.beta(w + 1, n - w + 1))),
}
for name, s in strategies.items():
    print(f"{name:9} average regret {np.mean([play(s, seed=k) for k in range(50)]):6.1f}")
```

```output
greedy    average regret  300.0
ε = 0.1   average regret   44.8
UCB       average regret   63.4
Thompson  average regret   30.1
```

**Regret** is the reward lost by not always pulling the best arm. Never exploring can lock onto a poor arm for good.

```bench
id: bandit-explore
title: Explore or exploit
fallback: Change the exploration rate and watch average reward.
```

## Reading the regret

Pure greed loses 300 on average, stuck on whatever looked best early. ε = 0.1 loses 45 but keeps paying for random pulls for ever. Thompson sampling loses 30, since it stops trying arms once it is sure they are poor.

## Where it is used

Choosing which headline, advert or treatment to show while learning which works (**adaptive testing**). Adding the situation (who the visitor is) gives a **contextual bandit**.

## Practise

<details><summary>Why does a fixed ε keep losing forever?</summary>
It keeps pulling poor arms at a constant rate.
</details>

## Key terms

* **Regret:** shortfall compared with the best choice.
