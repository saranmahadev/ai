You scale a model up, and the training loss suddenly jumps to nonsense after 15,000 steps. Nothing else changed. Look inside, and you find attention scores that have grown huge, a softmax that has become all-or-nothing, and gradients of zero. Normalising the queries and keys before the dot product removes the whole failure.

**You need:** [[RMSNorm vs LayerNorm]] and [[Multi-Head Attention]].

## How a softmax dies

Attention scores are dot products. Nothing stops the lengths of the query and key vectors from growing during training, and dividing by √d does not, because that factor is fixed while the vectors are not.

Once the scores are far apart, the softmax puts essentially all the weight on one key. That sounds decisive and is fatal: the output barely changes when the scores change, so the gradient through the softmax vanishes, and this head stops learning.

```python
import numpy as np
rng = np.random.default_rng(0)
d, n = 64, 20

def head(scale, normalise, rounds=200):
    out = np.zeros(3)
    for _ in range(rounds):
        out += np.array(once(scale, normalise))
    return out / rounds

def once(scale, normalise):
    q = rng.normal(0, scale, d); K = rng.normal(0, scale, (n, d))
    if normalise:
        q = q / np.linalg.norm(q) * np.sqrt(d)                      # length fixed, direction free
        K = K / np.linalg.norm(K, axis=1, keepdims=True) * np.sqrt(d)
    s = K @ q / np.sqrt(d)
    p = np.exp(s - s.max()); p /= p.sum()
    return s.std(), p.max(), (p * (1 - p)).sum()                    # spread of scores, largest weight, room to change

print("weight scale   plain: spread  top weight  gradient | normalised: spread  top weight  gradient")
for scale in (1.0, 2.0, 4.0, 8.0):
    a, b = head(scale, False), head(scale, True)
    print(f"{scale:9}   {a[0]:14.1f} {a[1]:10.2f} {a[2]:9.4f} | {b[0]:19.1f} {b[1]:10.2f} {b[2]:9.4f}")
```

```output
weight scale   plain: spread  top weight  gradient | normalised: spread  top weight  gradient
      1.0              1.0       0.23    0.8857 |                 1.0       0.22    0.8867
      2.0              3.9       0.68    0.4449 |                 1.0       0.21    0.8915
      4.0             15.2       0.91    0.1244 |                 1.0       0.21    0.8930
      8.0             60.8       0.98    0.0240 |                 1.0       0.21    0.8915
```

With plain attention, doubling the scale of the weights **quadruples** the spread of the scores, since both the query and the key grow. The softmax turns that into near-certainty: by a scale of 8 the head puts 98% of its weight on one key, and the room to change has fallen to about a thirtieth of what it was. With the lengths held fixed, all three columns stay where they started.

## The fix

Apply [[RMSNorm vs LayerNorm|RMSNorm]] to q and k, per head, just before the dot product:

$$\text{scores} = \frac{\text{RMSNorm}(Q)\,\text{RMSNorm}(K)^{\mathsf T}}{\sqrt d}$$

The direction of each vector still carries all the information about **what matches what**. Only the length, which carried nothing useful, is taken away. A learned scale per head gives back the ability to be decisive where that is wanted, under the control of a parameter that can be watched.

This is **QK-norm**. It was proposed for translation models ([Henry and others, 2020](https://arxiv.org/abs/2010.04245)) and became widely known when scaling a vision transformer to 22 billion parameters, where training diverged without it ([Dehghani and others, 2023](https://arxiv.org/abs/2302.05442)). Many current models include it.

## Why it is worth knowing even if a library does it for you

It is the clearest example of a general pattern in deep learning: **a quantity that nothing controls will drift, and something downstream will saturate.** The same reasoning produced [[Weight Initialization]], [[Batch Normalization]] and the normalisation inside the block. When a big run fails, the useful question is not "which hyperparameter" but "what grew without limit".

## What to watch

* **Log it.** The largest attention weight and the spread of the scores, per layer, during training. A slow climb towards 1.00 is the warning; the loss spike comes later.
* **It is not free.** Two normalisations per attention, per layer. The cost is small, and it is not zero.
* **It changes what the model can express.** A head that genuinely wants to key on magnitude, not direction, now cannot. In practice this seems not to matter, and it is an assumption, not a proof.
* **It is not the only such fix.** Capping the scores, normalising the output of each sublayer, and careful initialisation address related failures. They can be combined.

## Practise

<details><summary>Why does dividing by √d not prevent this?</summary>
√d is a constant chosen for the initial scale of the vectors. It does not track how those vectors grow during training.
</details>

<details><summary>Attention weights in one head are all nearly 1/n. Is that the same problem?</summary>
No, the opposite: the scores are too close together, so the head is not selecting anything. QK-norm with a learned scale that can grow is the lever there.
</details>

## Key terms

* **QK-norm:** normalising queries and keys before computing attention scores.
* **Softmax saturation:** one weight near 1, leaving almost no gradient.
