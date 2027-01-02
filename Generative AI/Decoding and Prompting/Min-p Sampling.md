Top-p keeps the smallest set of words whose probability adds up to 0.9. That sounds adaptive, and in one respect it is not: it judges a word by the company it keeps, not by how likely it is on its own. **Min-p** uses a simpler rule — keep anything at least a fixed fraction as likely as the best word — and behaves better when you want the model to be adventurous.

**You need:** [[Temperature and Nucleus (Top-p) Sampling]].

## One rule, relative to the leader

Find the most likely word. Keep every word whose probability is at least, say, 10% of that one. Drop the rest, renormalise, and sample.

The cut-off then moves by itself. When the model is sure, the leader is large, the bar is high, and almost nothing survives. When it is torn between many options, the leader is small, the bar is low, and the field stays open.

```python
import numpy as np
rng = np.random.default_rng(0)
logits = np.concatenate([[6.0, 5.8, 5.6, 5.5, 5.4], rng.normal(-4, 1.0, 1000)])   # 5 sensible words, 1000 junk ones

def kept(p, rule, value):
    order = np.argsort(-p)
    if rule == "top-p":
        n = int(np.searchsorted(np.cumsum(p[order]), value)) + 1
    else:
        n = int((p[order] >= value * p.max()).sum())                               # min-p
    chosen = order[:n]
    junk = p[chosen][chosen >= 5].sum() / p[chosen].sum()                          # share of the kept mass that is junk
    return n, junk

print("temperature   top-p 0.9: words  junk mass | min-p 0.1: words  junk mass")
for T in (1.0, 1.5, 2.0, 3.0):
    p = np.exp(logits / T); p /= p.sum()
    (n1, j1), (n2, j2) = kept(p, "top-p", 0.9), kept(p, "min-p", 0.1)
    print(f"{T:9} {n1:16} {j1:10.1%} | {n2:15} {j2:10.1%}")
```

```output
temperature   top-p 0.9: words  junk mass | min-p 0.1: words  junk mass
      1.0                5       0.0% |               5       0.0%
      1.5              385      19.3% |               5       0.0%
      2.0              706      59.5% |               5       0.0%
      3.0              820      88.0% |               5       0.0%
```

At temperature 1 the two agree: the five sensible words hold nearly all the mass, and both rules keep about those. Raise the temperature, and they part company. Top-p must still accumulate 0.9 of the mass, and since flattening has moved that mass into the thousand junk words, it has no choice but to let hundreds of them in. Min-p compares each word with the leader, and here it keeps the same five at every temperature.

That is not a coincidence. Dividing the logits by T and then comparing against a tenth of the leader is the same as comparing against the leader's probability raised to the power T, in the original distribution. So as you raise the temperature, min-p quietly becomes **stricter**. This is why it is usually paired with a high temperature: the temperature supplies the variety among the candidates, and min-p stops the list of candidates from growing.

What min-p cannot do is save you from a bad model. If a genuinely poor word sits within a tenth of the leader, no rule that looks only at probabilities will know.

## Why this matters at high temperature

Raising the temperature is how you ask for variety. It also flattens the distribution, which is exactly the case where top-p's total-mass rule lets nonsense in. Min-p is computed on the **already-flattened** probabilities, but because it compares against the leader rather than accumulating mass, the worst words stay out. In practice this lets you turn the temperature up further before the text falls apart ([Nguyen and others, 2024](https://arxiv.org/abs/2407.01082)).

Be careful with the evidence here. A later analysis found that the original paper's human evaluation and some of its benchmark comparisons did not support the size of the claimed improvement ([Schaeffer and others, 2025](https://arxiv.org/abs/2506.13681)). The method is simple, cheap and widely implemented, and "better than top-p" is not a settled result. Try both on your own task.

## Choosing the number

| Value | Effect |
| --- | --- |
| 0.2 and above | strict; only near-ties with the leader survive |
| 0.05 to 0.1 | a common range |
| 0.01 | permissive; mainly removes the worst tail |
| 0 | no filtering at all |

Unlike top-p, the number has a plain meaning you can state: *nothing at less than a twentieth of the leading word's probability*.

## The whole family

Every one of these is a rule for throwing words away before sampling:

* **top-k:** keep the k best. Ignores how sure the model is.
* **top-p:** keep until the mass reaches p. Adaptive in size, arbitrary at the edge.
* **min-p:** keep anything within a factor of the leader. Adaptive to confidence.
* **typical and entropy-based:** keep words whose surprise is close to the average surprise.

They are not exclusive, and most serving software lets you combine them. A common arrangement is a high temperature with min-p to catch the tail, and that is it. Adding three filters on top of each other makes the behaviour hard to predict and hard to debug.

## Practise

<details><summary>The model assigns 0.99 to one word. What does min-p 0.1 keep?</summary>
Only that word, unless another is at 0.099 or more, which it cannot be. Generation is effectively greedy at such steps, which is what you want.
</details>

<details><summary>Why can top-p let in a word the model gave a probability of 0.001?</summary>
Because it counts total mass. If the leading words are all small, the running total reaches p only after including a long tail.
</details>

## Key terms

* **Min-p:** keeping words whose probability is at least a fixed fraction of the most likely word's.
* **Truncation rule:** any method that removes unlikely words before sampling.
