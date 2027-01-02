Generating is limited by one large model step per token. **Speculative decoding** lets a small, fast model propose several tokens, which the large model checks in a single step.

**You need:** [[KV-Caching for Autoregressive Inference]].

## The idea

The large model can score several positions in one pass, but normally it cannot know the later tokens until it has chosen the earlier ones. A draft supplies guesses, and verification turns right guesses into free tokens.

## The acceptance rule

Let q be the draft model's distribution and p the large model's. The draft proposes x:

* accept it with probability min(1, p(x)/q(x));
* if rejected, sample instead from the positive part of p − q, renormalised.

The surprise: the result is distributed **exactly** as p.

```python
import numpy as np
rng = np.random.default_rng(0)
p = np.array([0.5, 0.3, 0.15, 0.05])             # large model
q = np.array([0.2, 0.5, 0.1, 0.2])               # draft model

n = 200_000
x = rng.choice(4, n, p=q)
accept = rng.random(n) < np.minimum(1, p[x] / q[x])
extra = np.maximum(p - q, 0)
x[~accept] = rng.choice(4, (~accept).sum(), p=extra / extra.sum())

print("wanted:   ", p)
print("obtained: ", np.round(np.bincount(x) / n, 3))
print(f"accepted {accept.mean():.3f} of drafts; theory {np.minimum(p, q).sum():.3f}")
```

```output
wanted:    [0.5  0.3  0.15 0.05]
obtained:  [0.499 0.3   0.152 0.049]
accepted 0.651 of drafts; theory 0.650
```

## Why the output is unchanged

Where the draft proposes a token too often (q > p), it is accepted only a fraction p/q of the time. The shortfall for tokens it proposes too rarely is made up exactly by the fallback sampling. The measured frequencies match p to within sampling noise, and the acceptance rate, 0.651, matches the theory, which is one minus half the total difference between p and q.

## The speed-up

The large model verifies k drafted tokens at once, at about the cost of one step. With acceptance rate a, a round yields on average:

```python
k = 4
for a in (0.5, 0.8, 0.95):
    tokens = sum(a ** i for i in range(k + 1))
    print(f"acceptance {a:.2f}: {tokens:.2f} tokens per large-model step")
```

```output
acceptance 0.50: 1.94 tokens per large-model step
acceptance 0.80: 3.36 tokens per large-model step
acceptance 0.95: 4.52 tokens per large-model step
```

The better the draft matches, the more is gained; drafting itself also takes some time. Sources: [Leviathan and others, 2022](https://arxiv.org/abs/2211.17192); [Chen and others, 2023](https://arxiv.org/abs/2302.01318).

## When it does not help

The speed-up comes from the large model being **idle**, waiting for memory while it produces one token at a time. Take that idleness away and there is nothing to win:

* **A full batch.** With many users served at once, the large model is already busy. Drafting then competes for the same chip, and total throughput can fall even though one user's text appears sooner.
* **A poor draft.** Acceptance depends on the draft agreeing with the large model. It is usually high on boilerplate and code, and low on unusual or creative text, so the gain varies by task and even within one answer.
* **A draft that is too big.** The draft's own cost is paid on every round, accepted or not. A model a tenth of the size is a common choice; a third is often too slow.

Measure acceptance on your own traffic before counting on the speed-up.

## Practise

<details><summary>Does a poor draft model make the output worse?</summary>
No. It only makes it slower, because more drafts are rejected.
</details>

## Key terms

* **Draft model:** the small model that proposes tokens.
