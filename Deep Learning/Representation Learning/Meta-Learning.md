Show a child one picture of a pangolin and they will know the next one. Ordinary networks need hundreds. **Meta-learning** trains a network not on a task, but on **becoming good at new tasks quickly**.

**You need:** [[Transfer Learning and Fine-Tuning]] and [[Multi-Task Learning]].

## Practising the learning itself

Normally an example is a picture with its label. In meta-learning an example is a **whole small task**: "here are five pictures of each of three unfamiliar animals; now sort these others". The network sees thousands of such tasks. What is scored is how well it does **after** a little practice on each.

So two loops run, one inside the other. The inner loop learns a task in a few steps. The outer loop improves the starting point from which the inner loop sets out.

## A good place to start from

A famous small test: each task is a wave with its own height and shift, and you see only 10 points of it. Three starting points are compared. *Random* has learned nothing. *Joint* was trained on all the waves mixed together. *Meta* was trained for quick learning.

```python
import numpy as np

def forward(p, x):
    a = np.tanh(x @ p[0] + p[1])
    b = np.tanh(a @ p[2] + p[3])
    return a, b, b @ p[4] + p[5]

def practise(p, x, y, steps, lr=0.02):
    """Ordinary gradient descent on one task, starting from p."""
    p = [q.copy() for q in p]
    for _ in range(steps):
        a, b, out = forward(p, x)
        d = 2 * (out - y) / len(x)
        db = d @ p[4].T * (1 - b * b)
        da = db @ p[2].T * (1 - a * a)
        for q, g in zip(p, (x.T @ da, da.sum(0), a.T @ db, db.sum(0), b.T @ d, d.sum(0))):
            q -= lr * np.clip(g, -5, 5)
    return p

r = np.random.default_rng(0)
random_start = [r.normal(0, 1, (1, 40)), r.uniform(-5, 5, 40), r.normal(0, 0.3, (40, 40)), np.zeros(40), r.normal(0, 0.3, (40, 1)), np.zeros(1)]
new_task = lambda r: (r.uniform(0.5, 4), r.uniform(0, np.pi))
wave = lambda task, x: task[0] * np.sin(x + task[1])

meta = joint = random_start
ROUNDS = 12000
for i in range(ROUNDS):
    task, x = new_task(r), r.uniform(-5, 5, (10, 1))
    learned = practise(meta, x, wave(task, x), 8)                          # inner loop: learn this wave
    pull = 0.5 * (1 - i / ROUNDS)
    meta = [m + pull * (l - m) for m, l in zip(meta, learned)]             # outer loop: move towards where it ended
    joint = practise(joint, x, wave(task, x), 1)                           # ordinary training on everything

xs = np.linspace(-5, 5, 100)[:, None]
print("error on new waves after    0     1     5    20 steps of practice")
for name, start in (("random", random_start), ("joint", joint), ("meta", meta)):
    t, rows = np.random.default_rng(1), []
    for _ in range(100):
        task, x = new_task(t), t.uniform(-5, 5, (10, 1))
        rows.append([np.mean((forward(practise(start, x, wave(task, x), k), xs)[2] - wave(task, xs)) ** 2) for k in (0, 1, 5, 20)])
    print(f"  {name:22}" + "".join(f"{e:6.2f}" for e in np.mean(rows, axis=0)))
```

```output
error on new waves after    0     1     5    20 steps of practice
  random                  7.88  7.35  2.12  1.15
  joint                   2.16  2.02  1.81  1.40
  meta                    2.05  0.73  0.25  0.19
```

Look down the first column. Before any practice, *joint* and *meta* are equally poor at a new wave. They must be: nobody can know a wave before seeing any of it.

Then look along the rows. After **one** step *meta* is far ahead, and after five it has nearly got it. *Joint* barely moves. It learned the **average** wave, which is close to a flat line, and that is not a place from which any particular wave is near.

Meta-learning found a starting point that is **good at becoming**, rather than good at being.

## The two classic recipes

* **MAML** ([2017](https://arxiv.org/abs/1703.03400)) computes exactly how a change of starting point would change the result after practice. That means a gradient through the practice itself, which is accurate and expensive.
* **Reptile** ([2018](https://arxiv.org/abs/1803.02999)), used above, just practises and moves the starting point towards where it ended up. It is almost as good and five lines long.

Another family does no practice at all. It learns a space in which a new class is simply the **average** of its few examples, and compares new pictures with those averages. These are prototypical networks ([2017](https://arxiv.org/abs/1703.05175)), and the idea is close to [[Contrastive Learning]].

## What became of it

For pictures, a surprise: take a large network pretrained in the ordinary way, add a simple classifier on top, and it often matches the clever methods. Good general features do much of the work.

And large language models do something that looks like meta-learning by accident. Give one three examples of a new task in the prompt and it performs it, with no change to its weights. Nobody trained that separately; it came with predicting text that is full of small tasks.

So the **question** is alive and the original recipes are less used. They still earn their place where no big pretrained model exists and tasks come in families: a robot arm adapting to a new tool, a sensor tuned to each patient.

## Where it goes wrong

The tasks must be alike. A network trained to adapt to waves will not adapt quickly to straight lines. What it learned *is* the family.

## Practise

<details><summary>Why is joint training a poor starting point for the waves?</summary>
Waves with different shifts cancel when averaged, so it learns something nearly flat, which is far from every particular wave.
</details>

<details><summary>You have one classifier to build, with 50 examples. Is meta-learning the tool?</summary>
Probably not. You need many related tasks to practise on. Start from a pretrained network instead.
</details>

## Key terms

* **Few-shot learning:** learning a new task from a handful of examples.
* **Inner and outer loop:** learning one task, and improving how tasks are learned.
