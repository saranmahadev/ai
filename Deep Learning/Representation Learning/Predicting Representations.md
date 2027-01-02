Cover half of a photo of a tree, and try to paint the rest. You'd know at once that there are leaves. But where exactly each leaf hangs, no one can know, and it doesn't matter. A network that is trained to predict pixels spends most of its effort on the leaves. What if it only had to predict **"leaves"**?

**You need:** [[Self-Supervised Learning]] and [[Self-Distillation]].

## Two places to make a guess

Hide a part, and predict it. That is the basic recipe of [[Self-Supervised Learning]]. The question is what to compare.

* **In pixels** (or words): the guess must match every detail, including what is pure chance.
* **In representations:** run the hidden part through an encoder as well, and predict **its vector**. The encoder is free to leave out what can't be predicted.

The second is called a **joint-embedding predictive architecture**, JEPA. For pictures: see some blocks, and predict the vectors of others ([Assran and others, 2023](https://arxiv.org/abs/2301.08243)).

## Why leaving things out helps

Here each "picture" has 20 numbers. Two of them follow a hidden state that changes smoothly. The other 18 flicker at random, and much more strongly, like leaves in the wind. The task: from now, predict the next moment.

```python
import numpy as np
rng = np.random.default_rng(0)
n = 20_000
state = np.zeros((n, 2))
c, s = np.cos(0.2), np.sin(0.2)
for t in range(1, n):
    state[t] = 0.99 * state[t - 1] @ np.array([[c, s], [-s, c]]) + rng.normal(0, 0.1, 2)
state /= state.std(0)
mix = np.linalg.qr(rng.normal(size=(20, 20)))[0]
X = np.hstack([state, rng.normal(0, 3.0, (n, 18))]) @ mix                  # everything is mixed together
now, nxt = X[:-1], X[1:]

def recovered(Z):                                                         # how much of the hidden state do two numbers hold?
    w = np.linalg.lstsq(np.c_[Z, np.ones(len(Z))], state[:-1], rcond=None)[0]
    return 1 - ((np.c_[Z, np.ones(len(Z))] @ w - state[:-1]) ** 2).mean() / state[:-1].var()

V = np.linalg.svd(X - X.mean(0), full_matrices=False)[2]
print(f"two numbers that describe the pixels best:    hold {recovered(now @ V[:2].T):.0%} of the state")

C0, C1 = now.T @ now / n, now.T @ nxt / n                                  # two numbers that can be predicted best
L = np.linalg.inv(np.linalg.cholesky(C0))
U, strength, _ = np.linalg.svd(L @ C1 @ L.T)
print(f"two numbers whose future is predictable best: hold {recovered(now @ L.T @ U[:, :2]):.0%} of the state")
err = ((nxt - now @ np.linalg.lstsq(now, nxt, rcond=None)[0]) ** 2).mean() / nxt.var()
print(f"predicting the pixels themselves: {err:.0%} of their variation stays unexplained")
```

```output
two numbers that describe the pixels best:    hold 0% of the state
two numbers whose future is predictable best: hold 100% of the state
predicting the pixels themselves: 99% of their variation stays unexplained
```

Describing the pixels well means describing the flicker, for that's where most of the movement is. Looking for what can be **predicted** finds the state at once. And note the last line: a network scored on pixels sees hardly any success, though it may have understood all there is to understand.

## The lazy way out, once more

If the encoder may leave out what is hard, it can leave out **everything**. Give every picture the same vector, and the prediction is perfect. It's the collapse from [[Self-Distillation]], and it needs a remedy here too. One encodes the hidden part with a slow copy and sends no gradient through it. Others demand that the vectors keep a certain spread. In the code above, it was the scaling to equal spread that ruled it out.

## What it's good for

* **Learning to see.** The vectors capture what is in a picture, with less training than filling in pixels takes.
* **Video and robots.** Predict the vector of the next moment, **given an action**. Then a robot can play through in its head what would happen, and choose. V-JEPA 2 was trained on more than a million hours of video, and then planned simple movements of a robot arm after only a few dozen hours of robot data ([2025](https://arxiv.org/abs/2506.09985)).

Some researchers, Yann LeCun above all, hold this to be a better road to machines that understand the world than predicting words. Others point out that predicting words has worked better than anyone expected. It's an open question.

## What you give up

* **No pictures.** It can't show you what it expects, since it predicts vectors. If you want to generate, you need something else.
* **Hard to check.** With pixels you see whether the guess is right. Here you can only test what the vectors are good for.
* **Who decides what is unimportant?** The encoder does. What it leaves out is gone. If your task depends on a detail that can't be predicted, such as the number on a plate, it may be missing.

## Practise

<details><summary>Why isn't collapse a problem when predicting pixels?</summary>
The target is fixed: the real picture. The network can't change it to make its job easier.
</details>

<details><summary>Predicting the next word is a kind of pixel prediction. Why does it work so well?</summary>
Words have already been boiled down by people. There's little flicker in them: nearly everything in a text carries meaning.
</details>

## Key terms

* **JEPA:** predicting the representation of a hidden part from the representation of a visible one.
* **Collapse:** representations that are all the same, and so easy to predict and useless.
