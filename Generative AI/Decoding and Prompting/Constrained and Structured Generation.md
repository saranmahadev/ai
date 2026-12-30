When output must be valid JSON, a date or one of a few labels, do not hope. **Block the illegal tokens** at each step.

**You need:** [[Greedy and Beam Search Decoding]].

## Masking by a grammar

A tiny format: `{"ok": true}` or `{"ok": false}`. At each step only the legal next pieces are allowed:

```python
import numpy as np
rng = np.random.default_rng(1)
vocabulary = ['{', '}', '"ok"', ':', 'true', 'false', 'yes', 'Sure!', ',']
logits = np.array([1.0, 0.2, 0.8, 0.5, 1.2, 0.9, 2.0, 2.5, 0.3])     # an unhelpful model
LEGAL = [['{'], ['"ok"'], [':'], ['true', 'false'], ['}']]

def sample(allowed=None):
    z = logits.copy()
    if allowed is not None:
        z[[i for i, t in enumerate(vocabulary) if t not in allowed]] = -np.inf
    p = np.exp(z - z.max())
    return vocabulary[rng.choice(len(vocabulary), p=p / p.sum())]

print("free:       ", " ".join(sample() for _ in range(5)))
print("constrained:", " ".join(sample(step) for step in LEGAL))
```

```output
free:        yes Sure! "ok" Sure! true
constrained: { "ok" : true }
```

The constrained output is valid **every time**, because invalid tokens have probability zero.

## What it cannot do

The format is guaranteed, the content is not: `"ok": true` may still be wrong. Forcing a rigid shape can also squeeze out reasoning, so let the model think in a free field first, then fill the structured one.

Libraries and hosted APIs apply JSON schemas or grammars this way ([Willard and Louf, 2023](https://arxiv.org/abs/2307.09702)).

## Practise

<details><summary>Why is this better than asking and then retrying?</summary>
It cannot fail the format, and needs no second call.
</details>

## Key terms

* **Constrained decoding:** restricting each step to tokens that keep the output valid.
