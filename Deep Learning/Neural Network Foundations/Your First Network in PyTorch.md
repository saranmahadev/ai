**PyTorch** supplies arrays that record their operations, so gradients come for free, along with layers, optimisers and GPU support.

**You need:** [[Backpropagation in General]].

The code here is not run by the site's checks; the outputs shown were produced with PyTorch 2 on a CPU, and yours may differ in the last digits.

## What the library does for you

As your code runs, PyTorch notes each operation and its inputs. Calling `backward` walks that record in reverse and applies the chain rule, the same procedure as [[Backpropagation in General]].

## Gradients without writing them

```python no-run
import torch

w = torch.tensor([2.0, -1.0], requires_grad=True)
x = torch.tensor([3.0, 4.0])
loss = (w @ x - 1) ** 2
loss.backward()
print(loss.item(), w.grad)
```

```text
1.0 tensor([6., 8.])
```

By hand: the error is w·x − 1 = 1, so the gradient is 2·1·x.

## The spiral network again

```python no-run
import numpy as np
import torch
from torch import nn

torch.manual_seed(0)
rng = np.random.default_rng(0)

def spirals(n):
    y = rng.integers(0, 2, n)
    r = rng.uniform(0.1, 1, n)
    a = 3.5 * r + np.pi * y + rng.normal(0, 0.15, n)
    X = np.c_[r * np.cos(a), r * np.sin(a)]
    return torch.tensor(X, dtype=torch.float32), torch.tensor(y)

(X, y), (T, t) = spirals(600), spirals(2000)

model = nn.Sequential(nn.Linear(2, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 2))
loss_fn = nn.CrossEntropyLoss()                       # takes logits, not probabilities
optimiser = torch.optim.SGD(model.parameters(), lr=0.05, momentum=0.9)

for step in range(1, 2001):
    rows = torch.randint(0, len(y), (64,))
    loss = loss_fn(model(X[rows]), y[rows])
    optimiser.zero_grad()                             # gradients accumulate unless cleared
    loss.backward()
    optimiser.step()

model.eval()
with torch.no_grad():
    accuracy = (model(T).argmax(dim=1) == t).float().mean()
print(f"parameters {sum(p.numel() for p in model.parameters())}   test accuracy {accuracy:.3f}")
```

```text
parameters 4482   test accuracy 0.998
```

## The five lines of every training loop

forward → loss → zero the gradients → backward → step.

## Why each line is there

`backward` **adds** to the stored gradients, so they must be cleared each step or old batches leak into the update. The forward pass builds the record, `backward` reads it, and `step` changes the weights using what it found. Leaving out any one of the five fails quietly: the loss just behaves oddly.

## Common mistakes

* Forgetting `zero_grad`.
* Applying softmax before `CrossEntropyLoss`.
* Evaluating without `eval()` and `no_grad()`.
* Model and data on different devices; move both with `.to("cuda")`.

## Sources

* The [PyTorch tutorials](https://pytorch.org/tutorials/).

## Practise

<details><summary>What happens if zero_grad is left out?</summary>
Each step adds the new gradient to the old ones.
</details>

## Key terms

* **Tensor:** an n-dimensional array.
* **Autograd:** automatic differentiation of recorded operations.
