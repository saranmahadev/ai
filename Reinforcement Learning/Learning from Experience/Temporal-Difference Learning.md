You are driving home and expect to arrive in 30 minutes. At the first corner there is a traffic jam, and now you think 45. You do not need to reach home to know that your first guess was too low. **Temporal-difference learning** corrects each guess by the **next** guess.

**You need:** [[Learning from Complete Episodes]].

## One step is enough

After each step there is a reward r and a new situation s′, about which we already have an opinion, V(s′). Together they make a better-informed estimate of where we just were:

$$V(s) \leftarrow V(s) + \alpha\,\big[\,r + \gamma V(s') - V(s)\,\big]$$

The bracket is the **temporal-difference error**: the surprise. If things turn out as expected it is zero, and nothing changes.

It feels like cheating. We improve a guess using another guess, which may itself be wrong. This is called **bootstrapping**. It works because the later guess is a little better: it is one step closer to the truth, and it contains one real reward.

![Learning from the next guess happens at once; waiting for the end means one lesson per journey.](_figures/bootstrap.svg)

## The same walk, two learners

Five squares, two doors, as before. Each learner gets the same hundred walks. We repeat it with 100 different sets of walks and show the average error.

```python
import numpy as np
true = np.arange(1, 6) / 6

def learn(method, alpha, seed, episodes=100):
    r, V, errors = np.random.default_rng(seed), np.full(5, 0.5), []
    for _ in range(episodes):
        s, path = 2, []
        while 0 <= s < 5:
            path.append(s)
            s += r.choice([-1, 1])
        outcome = float(s == 5)
        for i, here in enumerate(path):
            if method == "wait for the end":
                target = outcome
            else:
                target = V[path[i + 1]] if i + 1 < len(path) else outcome      # the next guess, or the end itself
            V[here] += alpha * (target - V[here])
        errors.append(np.sqrt(np.mean((V - true) ** 2)))
    return errors

print("average error after         1     10     25     50    100 walks")
for method, alpha in (("wait for the end", 0.02), ("wait for the end", 0.05), ("one step at a time", 0.05), ("one step at a time", 0.1)):
    e = np.mean([learn(method, alpha, seed) for seed in range(100)], axis=0)
    print(f"{method:19} α={alpha:<5}" + "".join(f"{e[i - 1]:7.3f}" for i in (1, 10, 25, 50, 100)))
```

```output
average error after         1     10     25     50    100 walks
wait for the end    α=0.02   0.232  0.199  0.157  0.108  0.076
wait for the end    α=0.05   0.231  0.179  0.143  0.116  0.116
one step at a time  α=0.05   0.229  0.175  0.111  0.056  0.036
one step at a time  α=0.1    0.222  0.129  0.057  0.056  0.054
```

With a good step size, learning one step at a time gets to an error of about 0.06 in 25 walks. Waiting for the end has not reached that in 100.

The reason is the noise. When you step from D to E, the target is V(E), which already sums up **many** earlier walks. The other method uses what happened to happen this time.

Notice the last row too. With α = 0.1 it is quickest at first and then stops improving, since it keeps reacting to each new walk. Start with larger steps and make them smaller.

## What bootstrapping costs

Early on, all guesses are wrong, and the learner copies wrong guesses from each other. News travels slowly: on the first walk that ends at the right door, **only E** learns anything. D hears of it on a later visit, and C later still. In a long corridor that takes many episodes. [[Looking Several Steps Ahead]] deals with it.

So there is a trade:

| | Wait for the end | One step |
| --- | --- | --- |
| Noise in each update | much | little |
| Error from using guesses | none | some, at first |
| Learns before the end | no | yes |

It is the trade between variance and bias ([[Bias, Variance and the Whole Picture]]) in another dress.

## In brains as well

In the 1990s researchers measured cells in monkeys that release dopamine. At first they fired when juice arrived. Once a light always announced the juice, they fired at the **light**, and no longer at the juice. If the juice then failed to come, they fell silent at that very moment. That is the pattern of a temporal-difference error, and the [paper that pointed it out](https://doi.org/10.1126/science.275.5306.1593) (Schultz, Dayan and Montague, 1997) joined two sciences.

The method is from [Sutton, 1988](https://doi.org/10.1007/BF00115009).

## Practise

<details><summary>V(s) = 5, the step gives reward 1, V(s′) = 6 and γ = 1. What is the error, and what happens to V(s)?</summary>
1 + 6 − 5 = 2. V(s) rises by α times 2: things turned out better than expected.
</details>

<details><summary>After learning is finished, the average temporal-difference error is zero. Does each single one have to be?</summary>
No. Chance still makes some steps better and some worse than expected. They cancel on average.
</details>

## Key terms

* **Temporal-difference error:** the difference between a guess and the better-informed guess one step later.
* **Bootstrapping:** updating an estimate from another estimate.
