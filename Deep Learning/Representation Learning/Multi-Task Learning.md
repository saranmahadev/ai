Someone who plays the piano learns the organ faster, because much of the skill is shared. **Multi-task learning** trains one network on several related jobs at once, so that each gets the benefit of the others' data.

**You need:** [[Transfer Learning and Fine-Tuning]].

## One trunk, several heads

The network starts with layers that all tasks share, the **trunk**. Then it splits into a small **head** for each task. A self-driving car might use one trunk to look at the camera image, and heads that find lanes, pedestrians and traffic lights.

Each example updates its own head **and** the trunk. So the trunk is pushed towards features useful for everything, which is a strong defence against memorising the quirks of any one task.

It also saves time when running: the expensive trunk is computed once for all the answers.

## When it helps, and when it hurts

Here are 20 small tasks with only 12 examples each and 20 inputs, far too little to learn any of them alone. In the first world, all the tasks secretly depend on the same **two** combinations of the inputs. In the second they have nothing in common.

```python
import numpy as np

def world(related, seed, n=12, tasks=20, d=20):
    r = np.random.default_rng(seed)
    if related:
        shared = np.linalg.qr(r.normal(size=(d, 2)))[0]            # two directions that matter to all
        W = shared @ r.normal(size=(2, tasks))
    else:
        W = r.normal(size=(d, tasks)) * np.sqrt(2 / d)             # each task is its own affair
    X = r.normal(size=(tasks, n, d))
    Y = np.einsum("tnd,dt->tn", X, W) + r.normal(0, 0.3, (tasks, n))
    return X, Y, W

def learn_alone(X, Y):
    d = X.shape[2]
    return np.stack([np.linalg.solve(x.T @ x + 0.5 * np.eye(d), x.T @ y) for x, y in zip(X, Y)], axis=1)

def learn_together(X, Y):
    d = X.shape[2]
    trunk = np.linalg.svd(learn_alone(X, Y))[0][:, :2]
    for _ in range(50):
        heads = np.stack([np.linalg.lstsq(x @ trunk, y, rcond=None)[0] for x, y in zip(X, Y)], axis=1)
        A = np.concatenate([np.einsum("nd,k->ndk", x, h).reshape(len(x), -1) for x, h in zip(X, heads.T)])
        trunk = np.linalg.solve(A.T @ A + 1e-3 * np.eye(2 * d), A.T @ Y.ravel()).reshape(d, 2)
    return trunk @ heads

error = lambda guess, W: ((guess - W) ** 2).sum() / (W ** 2).sum()   # 0 is perfect, 1 is as bad as knowing nothing
for name, related in (("related tasks", True), ("unrelated tasks", False)):
    runs = [world(related, s) for s in range(5)]
    alone = np.mean([error(learn_alone(X, Y), W) for X, Y, W in runs])
    both = np.mean([error(learn_together(X, Y), W) for X, Y, W in runs])
    print(f"{name:16} alone {alone:.2f}   together {both:.2f}")
```

```output
related tasks    alone 0.47   together 0.03
unrelated tasks  alone 0.44   together 2.02
```

When the tasks are related, sharing cuts the error to a small fraction. Each task has 12 examples, but the trunk sees all 240.

When they are not, the same design does **far worse** than learning alone, worse even than guessing zero. The trunk has room for two ideas and twenty tasks are fighting over them. This is called **negative transfer**, and it is the main risk of the method.

## Keeping tasks from fighting

* **Balance the losses.** If one task's loss is in metres and another's is a probability, the larger number takes over the trunk. Scale them so that each has a similar pull. One method learns the weights from how noisy each task is ([Kendall and others, 2017](https://arxiv.org/abs/1705.07115)).
* **Watch each task separately.** The total loss can fall while one task quietly gets worse.
* **Give the trunk room.** A trunk that is too small forces tasks to compete. Much of the trouble above would fade with a wider one.
* **Compare with separate models.** Always. It is the only way to notice negative transfer.

## Choosing tasks

Ask whether an expert at one would have a head start at the other. Finding the edges of objects and judging their distance: yes. Reading X-rays and recognising birdsong: no.

Sometimes a task is added purely to help another. Predicting the next word as well as the sentiment of a review gives the trunk much more to learn from. Such a task is called **auxiliary**, and its head is thrown away afterwards.

## The idea at its largest

A large language model trained on instructions is multi-task learning with thousands of tasks, and the "head" for each is the wording of the request. With enough tasks, something new appears: the model can handle tasks it was never trained on, since it has learned what tasks have in common.

## Practise

<details><summary>Adding a third task improved it and made the first worse. What would you try?</summary>
Lower the third task's weight in the loss, widen the trunk, or give the first task its own model. Then compare each with separate training.
</details>

<details><summary>Why does sharing help most when each task has few examples?</summary>
The shared part is learned from all the examples together. A task with plenty of its own data could have learned those features alone.
</details>

## Key terms

* **Trunk and heads:** the shared layers, and the small task-specific ends.
* **Negative transfer:** tasks making each other worse by sharing.
