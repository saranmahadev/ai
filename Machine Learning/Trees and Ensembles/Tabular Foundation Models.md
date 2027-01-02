For twenty years, the answer to "I have a table, what should I use?" was boosted trees. Since 2025 there is a serious rival. It was never trained on **your** table at all. You show it the table, and it answers.

**You need:** [[Gradient Boosting]] and [[Ridge and Lasso]].

*Last reviewed January 2027.*

## Learning how to learn from tables

A usual model starts knowing nothing. It meets your 500 rows, and everything it will ever know comes from them.

Now suppose someone had solved a hundred million small tables before. They would have a feeling for it: which patterns are common, when a column is probably noise, how far one may trust 500 rows.

This is the recipe of **TabPFN** ([Hollmann and others, 2025](https://doi.org/10.1038/s41586-024-08328-6)). Make up millions of tables by drawing random rules for how columns influence each other. Hide some answers. Train one large network to fill them in, from the rest of the table.

Your table then goes in **as input**: all training rows with their answers, and the new rows without. Out come the predictions. There is no fitting, and nothing to tune.

## The idea in miniature

It helps to see why made-up practice can be useful. Here the made-up "tables" are simple: points on a line with a random slope, and noise. The learner sees only 4 points. What it gets from its practice is a sense of which slopes are likely.

```python
import numpy as np
rng = np.random.default_rng(0)

def tables(n, rows=4):
    slope = rng.normal(0, 1, n)                                  # in this world, slopes are mostly modest
    x = rng.uniform(-1, 1, (n, rows + 1))
    y = slope[:, None] * x + rng.normal(0, 0.7, (n, rows + 1))
    return x, y

x, y = tables(200_000)
sxy, sxx = (x[:, :4] * y[:, :4]).sum(1), (x[:, :4] ** 2).sum(1)
ridges = np.linspace(0, 3, 61)                                    # practice: which amount of caution worked best?
err = [np.mean((y[:, 4] - sxy / (sxx + r) * x[:, 4]) ** 2) for r in ridges]
learned = ridges[np.argmin(err)]

x, y = tables(50_000)                                             # new tables it has never seen
sxy, sxx = (x[:, :4] * y[:, :4]).sum(1), (x[:, :4] ** 2).sum(1)
for name, r in (("fit each table on its own", 0.0), ("with what practice taught", learned)):
    print(f"{name:27} error {np.mean((y[:, 4] - sxy / (sxx + r) * x[:, 4]) ** 2):.3f}")
print(f"caution learned: {learned:.2f}")
```

```output
fit each table on its own   error 0.661
with what practice taught   error 0.588
caution learned: 0.50
```

With 4 rows, experience from other tables is worth more than anything you could squeeze out of these. TabPFN learns far richer things than one number, and the principle is the same.

It also shows the weakness. The experience helps only if your table **resembles** the made-up ones.

## How good is it?

In the original study, it beat well-tuned trees on tables of up to 10,000 rows and 500 columns, in seconds. A later version names 50,000 rows and 2,000 columns as its target ([2025](https://arxiv.org/abs/2511.08667)). That report comes from its makers.

An independent benchmark that is kept up to date, [TabArena](https://arxiv.org/abs/2506.16791), paints a calmer picture. Boosted trees remain strong, the best neural methods have caught up with them, and the foundation models lead on **small** tables. The very best results come from combining different kinds ([[Stacking]]).

## When to try one

| Your table | First choice |
| --- | --- |
| up to some ten thousand rows | both, and compare |
| hundreds of thousands of rows or more | boosted trees |
| must answer in a millisecond | boosted trees |
| no time to tune | the foundation model |
| you must explain every decision | a linear model or a small tree |

## The catches

* **Every prediction reads the whole table.** There is no small trained model to ship. It needs a graphics card, and is slow if you need millions of answers. Some versions can be distilled into a small network or trees.
* **Size.** The cost grows quickly with rows and columns.
* **Your data goes where the model runs.** With a hosted service, that means the entire table.
* **The licence.** Not every version may be used commercially. Look before you build on it.
* **It doesn't read your mind.** Leaks, wrong labels and a shifted world hurt it just as much ([[Pipelines and Leakage]]).

## Practise

<details><summary>Why can it be trained on invented tables, when a language model cannot be trained on invented words?</summary>
What it must learn is how answers depend on columns, and a wide mix of random rules covers much of that. Real tables carry facts about the world too, and those it doesn't learn.
</details>

<details><summary>You have 300 patients and 20 measurements. What do you compare?</summary>
Logistic regression, boosted trees and a tabular foundation model, by repeated cross-validation. With 300 rows, differences below a few points are luck.
</details>

## Key terms

* **Tabular foundation model:** a network trained in advance on many tables, which takes a new table as input.
* **Prior:** what it expects before seeing your data, here learned from made-up tables.
