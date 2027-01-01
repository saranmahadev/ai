At the end of training the weights do not sit still. They rattle around a good spot, pushed about by each batch. The last step leaves them wherever they happen to be. Take the **average** of where they have been, and you usually get a better network, for nothing.

**You need:** [[Batch Size and Training Dynamics]] and [[Early Stopping and Ensembling Deep Nets]].

## A moth round a lamp

Photograph a moth circling a lamp, and the picture shows it somewhere off to one side. Average a hundred photographs, and the blur is centred on the lamp.

Each batch gives a slightly wrong direction. Near the bottom of the valley the true slope is small, so the errors dominate, and the weights circle.

## A running average

Keep a second copy of the weights, and after each step move it a little towards the current ones:

$$\bar w \leftarrow \beta\,\bar w + (1-\beta)\,w$$

With β = 0.99 the copy remembers about the last 1/(1 − β) = 100 steps. This is an **exponential moving average**, or EMA. Training itself never looks at the copy. You use it only to test, and at the end.

```python
import numpy as np
rng = np.random.default_rng(0)
d = 20
truth = rng.normal(size=d)
X = rng.normal(size=(4000, d)); y = X @ truth + rng.normal(0, 1.0, 4000)
excess = lambda w: np.sum((w - truth) ** 2)                 # how far from the best possible

w = np.zeros(d); copies = {0.9: w.copy(), 0.99: w.copy(), 0.999: w.copy()}
print("step   last weights   average 0.9   0.99   0.999")
for step in range(1, 3001):
    i = rng.integers(0, 4000, 8)
    w = w - 0.05 * X[i].T @ (X[i] @ w - y[i]) / 8
    for b in copies:
        copies[b] = b * copies[b] + (1 - b) * w
    if step in (50, 200, 1000, 3000):
        print(f"{step:4}   {excess(w):10.3f}   {excess(copies[0.9]):10.3f}   {excess(copies[0.99]):6.3f}  {excess(copies[0.999]):6.3f}")
```

```output
step   last weights   average 0.9   0.99   0.999
  50        0.372        0.693    8.603  14.282
 200        0.049        0.039    0.481  10.657
1000        0.088        0.046    0.014   2.220
3000        0.070        0.059    0.018   0.063
```

## Reading the table

Look at the last row first. The average with 0.99 is about four times closer to the truth than the weights that were being trained.

Now the column for 0.999. It is far **worse** at first, because it still remembers the start, and after 3,000 steps it has only just caught up. A long memory smooths more and lags more. Hence the rule: use a longer memory for a longer run, and do not judge the average early on. Many programs begin with a small β and raise it as training goes on.

## Other ways to get the same effect

* **Lower the learning rate** towards the end. The circles shrink by themselves ([[Learning Rate Schedules and Warmup]]). If you already do so, averaging gains less.
* **Average a few snapshots** taken late in training, with the learning rate kept fairly high between them. This is **stochastic weight averaging** ([Izmailov and others, 2018](https://arxiv.org/abs/1803.05407)).
* **Average the predictions** of several networks. That is stronger, and costs several times as much to run. The average of weights costs the same as one network.

## Why the average of weights is a sensible network at all

Two networks trained from different starting points cannot be averaged: unit 7 in one does something else than unit 7 in the other. Points along **one** run are different. They are close together, and the loss between them is usually smooth.

## Where you meet it

Generators such as [[Diffusion Models]] are nearly always used with averaged weights, because small errors in the weights show as visible faults in the pictures. Some self-supervised methods use the slow copy as a **teacher** for the quick one.

## Mistakes to avoid

* **Saving the wrong copy.** Save both: the trained weights to carry on training, and the average to use.
* **Forgetting batch normalisation.** Its stored statistics belong to the other weights. Average them too, or compute them afresh ([[Batch Normalization]]).
* **Comparing unfairly.** When you test two methods, use the average for both or for neither.

## Practise

<details><summary>With β = 0.9999, roughly how many steps does the average remember? What follows for a run of 2,000 steps?</summary>
About 10,000. The average would still be dominated by the starting weights, so choose a smaller β.
</details>

<details><summary>Does the running average change the path that training takes?</summary>
No. It is only a copy. The gradient is computed from the ordinary weights.
</details>

## Key terms

* **Exponential moving average (EMA) of weights:** a copy of the weights that follows them slowly, and forgets old values gradually.
* **Stochastic weight averaging:** the plain average of several snapshots from late in training.
