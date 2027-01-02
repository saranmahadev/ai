Most models are trained once, on a heap of data, and then frozen. But the world sends its examples one after the other, and doesn't stop. An **online** learner looks at each once, adjusts itself a little, and throws it away.

**You need:** [[The Learning Loop]] and [[Distribution Shift]].

## Predict, see, adjust

1. An example arrives. Predict.
2. The true answer comes. Note how wrong you were.
3. Take one small step to do better next time.

There's no store of old data, and no big training run. Memory stays the same after a billion examples. That makes it right for streams that are too large to keep, for devices with little room, and for worlds that **change**.

```python
import numpy as np
rng = np.random.default_rng(0)
n, d = 6000, 5
w_true = rng.normal(size=d)
X = rng.normal(size=(n, d))
y = np.empty(n)
for t in range(n):
    if t == 3000:
        w_true = rng.normal(size=d)                              # overnight, the rules change
    y[t] = X[t] @ w_true + rng.normal(0, 0.3)

frozen = np.linalg.lstsq(X[:1000], y[:1000], rcond=None)[0]       # trained once, on the first 1000
def online(rate):
    w, err = np.zeros(d), []
    for x, target in zip(X, y):
        e = x @ w - target                                       # predict first, then learn
        err.append(e ** 2)
        w -= rate * e * x
    return np.array(err)

print("average error   1000-3000   3000-3200   5000-6000")
e = (X @ frozen - y) ** 2
for name, e in (("frozen", e), ("slow (0.002)", online(0.002)), ("medium (0.03)", online(0.03)), ("fast (0.15)", online(0.15))):
    print(f"{name:15} {e[1000:3000].mean():8.2f} {e[3000:3200].mean():11.2f} {e[5000:].mean():11.2f}")
```

```output
average error   1000-3000   3000-3200   5000-6000
frozen              0.09        4.82        5.20
slow (0.002)        0.10        3.36        0.09
medium (0.03)       0.10        0.52        0.10
fast (0.15)         0.17        0.26        0.17
```

## Reading the table

* The **frozen** model is the best as long as nothing changes. When the rules change it is lost, and stays lost.
* The **medium** learner pays a little extra in quiet times. After the change, it finds its way back.
* The **fast** one recovers quickest. But it never settles, since it runs after every bit of noise.
* The **slow** one is steady, and late.

So the learning rate is a statement about the world: how fast do things change here?

## The fairest test there is

Every prediction was made **before** the answer was seen. So the running average of the errors is an honest score, without any need to hold data back. It's called **test-then-train**, or prequential evaluation.

Theory gives a surprising promise. Certain online learners do nearly as well, over a long run, as the best fixed model chosen **afterwards** with all the data in hand. And that holds even if the examples come from an enemy. The gap is called **regret**.

## What can go wrong

* **It believes everything.** A broken sensor for an hour, and the model has learned the fault. Limit the size of each step, reject absurd values, and keep saved copies to go back to.
* **It can be steered.** Whoever supplies examples can teach it. A chatbot that learned from its users on the open internet was spouting hate within a day, in 2016. Never learn directly from strangers.
* **It forgets.** What hasn't come up for a while fades. How to prevent that is a topic of its own in the [[Deep Learning]] course.
* **Answers come late.** Whether a loan is repaid, you know in three years. Until then, there is nothing to learn from.
* **Order matters.** If all the cheap products come first, it learns cheap. Mix where you can.

## Online, or retrain often?

Often, a simple routine is enough: retrain every night on the last 90 days ([[When to Retrain]]). It's easier to test, and easier to undo. Online learning earns its keep if things change by the **minute**, such as in advertising, spam and prices, or if you may not store the data.

In scikit-learn, models with `partial_fit` can learn in pieces. The library River is made for streams.

## Practise

<details><summary>Why is a constant learning rate used here, when it normally shrinks over time?</summary>
A rate that shrinks to nothing freezes the model. In a changing world it must be able to keep moving.
</details>

<details><summary>Your online model got worse overnight. What do you look at first?</summary>
The data that came in overnight. Then go back to yesterday's copy while you find out.
</details>

## Key terms

* **Online learning:** updating a model example by example, as they arrive.
* **Test-then-train:** scoring each prediction before learning from its answer.
* **Regret:** how much worse you did than the best fixed model in hindsight.
