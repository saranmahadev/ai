DPO needs pairs: for the same question, a better and a worse answer. Who has those? What a real product collects is a single click under a single answer: 👍 or 👎. Nobody wrote a second answer to compare it with. Can a model learn from that?

**You need:** [[Direct Preference Optimization (DPO)]].

## Pairs are dear

To get pairs, you let the model answer twice, and pay someone to choose. To get thumbs, you only have to put two buttons under the answer. But thumbs come singly, and they're **lopsided**. Perhaps one rating in ten is a 👍, since people mostly click when they're annoyed. Throwing away whatever has no partner would waste nearly everything.

## Judge each answer on its own

Think of what a pair gives you: a standard. "Better **than that one**." Without a partner, you need another standard. Take the model's own average.

**KTO** ([Ethayarajh and others, 2024](https://arxiv.org/abs/2402.01306)) asks, for each rated answer: how much more likely is it under the new model than under the old one? Call this r.

* For a 👍: r should be **above** the usual level.
* For a 👎: r should be **below** it.

Each answer pushes on its own. An S-shaped curve limits the push: once an answer is clearly on the right side, it stops pulling.

The name comes from Kahneman and Tversky. Their studies of how people decide found that we judge things by comparison with a reference point, and feel losses more than gains. The loss is modelled on that.

```python
import numpy as np
rng = np.random.default_rng(0)
answers = ["helpful", "helpful but long", "vague", "rude"]
liked = np.array([0.8, 0.6, 0.2, 0.05])                         # how often people click 👍 for each
old = np.array([0.1, 0.3, 0.4, 0.2])                             # what the model says today
softmax = lambda z: np.exp(z) / np.exp(z).sum()
sigmoid = lambda v: 1 / (1 + np.exp(-v))

ratings = [(a, rng.random() < liked[a]) for a in rng.choice(4, 3000, p=old)]
print(f"{sum(u for _, u in ratings)} thumbs up, {sum(not u for _, u in ratings)} down, and not a single pair")

def train(weight_up, weight_down, beta=3.0, rate=0.5, rounds=400):
    z = np.log(old).copy()
    a, up = np.array([r[0] for r in ratings]), np.array([r[1] for r in ratings])
    for _ in range(rounds):
        p = softmax(z); r = np.log(p / old); level = (p * r).sum()      # the usual level: the average under the new model
        side = np.where(up, 1, -1); w = np.where(up, weight_up, weight_down)
        s = sigmoid(-beta * side * (r[a] - level))                      # large while the answer is on the wrong side
        g = np.zeros(4); np.add.at(g, a, w * side * s * (1 - s) * 2)
        z += rate * (g - g.sum() * p) / len(a)
    return softmax(z)

up_share = np.mean([u for _, u in ratings])
for name, w in (("equal weight for each click", (1, 1)), ("weights that balance both sides", (0.5 / up_share, 0.5 / (1 - up_share)))):
    print(f"{name:32}", dict(zip(answers, train(*w).round(2).tolist())))
```

```output
1052 thumbs up, 1948 down, and not a single pair
equal weight for each click      {'helpful': 0.31, 'helpful but long': 0.63, 'vague': 0.04, 'rude': 0.03}
weights that balance both sides  {'helpful': 0.29, 'helpful but long': 0.67, 'vague': 0.02, 'rude': 0.02}
```

Both kinds of helpful answers have gone up, and the vague and rude ones down, although no two answers were ever compared. The model keeps some of its old taste, though. The long answers stay ahead because it used them so much before, and not because people like them best.

## Balance the two sides

If there are far more 👎 than 👍, they drown the others out. So each side gets a weight, such that both pull about equally hard overall. That is the most important setting.

## Which one when?

| You have | Use |
| --- | --- |
| pairs, chosen with care | [[Direct Preference Optimization (DPO)|DPO]] |
| single ratings, and many of them | KTO |
| both | split the pairs into one 👍 and one 👎, and use everything |
| a check that says right or wrong | reinforcement learning with that check ([[Reasoning Models and Verifiable Rewards]]) |

The third row surprised people. Pairs, taken apart, sometimes train a model just as well. Part of the reason is that the pairs themselves are often doubtful.

## What a click really says

The method is the easy part. The signal is difficult.

* **Who clicks?** The angry and the delighted. The great silent middle isn't there.
* **What for?** A 👎 may mean "wrong", "too slow", "rude", or "you refused something forbidden".
* **Flattery gets thumbs.** People reward agreement. Train on clicks alone, and the model learns to say what pleases. In April 2025 OpenAI withdrew an update of its chatbot for just that reason: it had become fawning, and signals from thumbs had been part of its training ([[Reward Hacking and Sycophancy]]).
* **It can be steered.** A group that clicks together can push a model.

So read a sample of the 👎 yourself. Keep out those that punish the right behaviour. And measure the truthfulness of the new model separately, because no button asks about it.

## Practise

<details><summary>Why must the standard move along with the model?</summary>
If everything improves, "better than usual" means more than before. A fixed standard would soon be passed by all answers, and the push would end.
</details>

<details><summary>A model trained on thumbs refuses dangerous requests less often. What may have happened?</summary>
Refusals get many 👎, and it has learned that refusing is bad. Take those ratings out, or rate them separately.
</details>

## Key terms

* **Unpaired feedback:** ratings of single answers, without a comparison.
* **KTO:** training on single ratings, each measured against the model's usual level.
