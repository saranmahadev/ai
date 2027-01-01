A plain graph network averages a node's neighbours, as if every friend's opinion were worth the same. **Graph attention** lets each node decide **which neighbours to listen to**.

**You need:** [[Graph Neural Networks]] and [[Self-Attention from Scratch]].

## The trouble with averaging

Averaging works when neighbours are alike. Papers mostly cite papers in their own field, so a paper's neighbours tell you its field.

But fraudsters connect to ordinary customers, and a word links to both related and unrelated ones. Averaging then mixes in noise, and a node can end up knowing **less** than it did alone.

## Weigh, then average

For each neighbour, compute a score from the two nodes' features, turn the scores into weights that add to 1 with a softmax, and take the weighted average. It is the attention you know from Transformers, with one restriction: a node may look only at its **neighbours**, not at everyone.

How much does that buy? Make 2,000 nodes of two kinds, give each a noisy reading of its kind, and connect it to 8 neighbours. What varies is how many neighbours are of the same kind.

```python
import numpy as np
r = np.random.default_rng(0)
n = 2000

print("neighbours alike   node alone   plain average   attention")
for alike in (0.9, 0.6, 0.4):
    kind = r.integers(0, 2, n)
    reading = np.where(kind[:, None] == 1, 1.0, -1.0) + r.normal(0, 1.2, (n, 2))
    friends = np.array([[r.choice(np.flatnonzero(kind == (k if r.random() < alike else 1 - k))) for _ in range(8)] for k in kind])
    group = np.c_[np.arange(n), friends]                              # each node also listens to itself
    values = reading[group]                                           # shape: node, neighbour, feature

    score = 0.5 * np.einsum("nd,nkd->nk", reading, values)            # higher when two readings agree
    weight = np.exp(score - score.max(1, keepdims=True))
    weight /= weight.sum(1, keepdims=True)

    right = lambda z: np.mean((z.sum(1) > 0) == kind)
    print(f"{alike:12.0%} {right(reading):14.0%} {right(values.mean(1)):15.0%} {right((weight[:, :, None] * values).sum(1)):11.0%}")
```

```output
neighbours alike   node alone   plain average   attention
         90%            87%             99%         95%
         60%            87%             75%         89%
         40%            89%             43%         84%
```

Three rows, three different winners.

* **Mostly alike (90%).** The plain average is best. Eight good opinions cancel each other's noise, and attention, by listening selectively, throws some of that away.
* **Mixed (60%).** Averaging now does worse than ignoring the neighbours altogether. Attention picks out the ones that agree and gains a little.
* **Mostly unlike (40%).** Averaging is a disaster, worse than a coin. Attention limits the damage and still loses to the node on its own.

So attention is not a free improvement. It is **insurance** against bad neighbours, and it has a price when the neighbours are good.

(Here the score is fixed by hand. A real network learns it, along with features that make the comparison useful.)

## The original, and its repair

GAT ([Veličković and others, 2017](https://arxiv.org/abs/1710.10903)) introduced this, with several attention heads side by side.

Four years later it was found to have a blind spot. Because of the order of two operations in its formula, **all** nodes ranked their neighbours in the same order: if node 5 was the most attractive neighbour for one node, it was so for everyone. Swapping the two operations fixed it. Use the repaired version, **GATv2** ([2021](https://arxiv.org/abs/2105.14491)).

## Choosing

First find out how alike connected nodes are: among the labelled nodes, what share of links join the same class?

| Share of alike links | Try |
| --- | --- |
| high | plain averaging, simple and fast |
| middling | graph attention |
| low | keep each node's own features separate from its neighbours', so that the network can learn "unlike my friends" |

And always compare with a model that ignores the graph. If that one wins, the links are not telling you what you hoped.

## Where it goes wrong

* **Popular nodes.** A celebrity with a million followers makes attention over all of them costly. Sample some.
* **Reading weights as reasons.** A high weight means the neighbour was used. It does not prove that it decided the answer.

## Practise

<details><summary>Why can averaging neighbours do worse than guessing?</summary>
If most neighbours are of the other kind, their average points confidently to the wrong answer.
</details>

<details><summary>In a network of people who pass each other counterfeit money, would you expect similar neighbours?</summary>
Partly not: fraudsters mostly deal with honest people. Plain averaging would make them look honest.
</details>

## Key terms

* **Graph attention:** weighting each neighbour by a learned score before averaging.
* **Homophily:** the tendency of connected nodes to be alike.
