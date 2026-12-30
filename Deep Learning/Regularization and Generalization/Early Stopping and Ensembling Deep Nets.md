Two cheap, reliable ways to generalise better: **stop** training before the model memorises, and **average** several models.

**You need:** [[Overfitting and Double Descent]] and [[Cross-Validation]].

## Why stopping works

Networks tend to learn broad patterns first and the peculiarities of individual examples later. Validation loss shows when the second phase starts to hurt.

## Early stopping

```python
def stop_at(losses, patience=3):
    best, best_epoch, waited = float("inf"), 0, 0
    for epoch, loss in enumerate(losses, 1):
        if loss < best:
            best, best_epoch, waited = loss, epoch, 0
        else:
            waited += 1
        if waited >= patience:
            return epoch, best_epoch, best
    return len(losses), best_epoch, best

validation = [0.90, 0.62, 0.48, 0.41, 0.43, 0.40, 0.42, 0.45, 0.47, 0.52]
print("stopped at epoch %d, keeping the weights from epoch %d (loss %.2f)" % stop_at(validation))
```

```output
stopped at epoch 9, keeping the weights from epoch 6 (loss 0.40)
```

**Patience** avoids stopping at one unlucky blip. Keep a copy of the best weights. The validation set is now used for a choice, so report the final score on the test set.

## Reading the run

Training stopped at epoch 9 and returned the weights of epoch 6, the best seen. The patience of three epochs is the price of not being fooled by one bad reading.

## Ensembling

Train several networks from different random starts and average their probabilities.

```python
import numpy as np
rng = np.random.default_rng(0)
truth = rng.integers(0, 2, 5000)
signal = 2 * truth - 1
shared = rng.normal(0, 0.8, 5000)                       # mistakes all members share
members = [signal + shared + rng.normal(0, 1.2, 5000) for _ in range(5)]

acc = lambda s: np.mean((s > 0) == truth)
print("single members:", [round(float(acc(m)), 3) for m in members])
print("average of five:", round(float(acc(np.mean(members, axis=0))), 3))
print("limit with endless members:", round(float(acc(signal + shared)), 3))
```

```output
single members: [0.755, 0.755, 0.761, 0.758, 0.758]
average of five: 0.851
limit with endless members: 0.893
```

Averaging removes the errors the members **do not** share, and cannot touch the rest.

**Deep ensembles** also give better-calibrated uncertainty ([Lakshminarayanan and others, 2016](https://arxiv.org/abs/1612.01474)). The price is K times the training and serving cost; [[Knowledge Distillation]] can compress an ensemble into one model. Averaging the weights of checkpoints along one run is a cheaper relative.

## Why averaging helps here

Each member is right about 76% of the time, and they are wrong on **different** cases. Where most lean the right way, the average is right. Five give 0.851; more would approach 0.893. If all members made the same mistakes, averaging would change nothing.

## Practise

<details><summary>Why do different random starts help?</summary>
They lead to different solutions whose errors partly differ.
</details>

## Key terms

* **Patience:** how long to wait for improvement before stopping.
