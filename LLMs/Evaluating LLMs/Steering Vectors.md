Inside a model, ideas correspond to **directions**. If you can find the direction for an idea, you can push the model along it while it runs, and change what it does without changing a single weight.

**You need:** [[Interpreting Language Models]] and [[Embeddings and Similarity Search]].

## Finding a direction by subtraction

Collect the model's inner activity for two groups that differ in one way: polite and rude sentences, say. Average each group. Subtract one average from the other. What the groups have in common cancels, and what is left points from rude to polite.

That difference is a **steering vector**. Add it to the activity of any later sentence, and the model leans that way.

## Turning 3s into 8s

The method is easiest to see in a small network that reads digits. Take the average inner activity for 8s, subtract that for 3s, and add the result while the network looks at a **3**. The picture is not touched. Neither are the weights.

```python
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)
order = np.random.default_rng(0).permutation(len(y))
X, y = X[order] / 16, y[order]
X, test_X, y, test_y = X[:1300], X[1300:], y[:1300], y[1300:]

r = np.random.default_rng(0)
W1, b1, W2, b2 = r.normal(0, 0.15, (64, 64)), np.zeros(64), r.normal(0, 0.15, (64, 10)), np.zeros(10)
inner = lambda x: np.maximum(x @ W1 + b1, 0)
for _ in range(1500):                                             # train it in the ordinary way
    h = inner(X)
    z = h @ W2 + b2
    p = np.exp(z - z.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
    d = (p - np.eye(10)[y]) / len(X)
    back = d @ W2.T * (h > 0)
    W2 -= 0.3 * h.T @ d; b2 -= 0.3 * d.sum(0); W1 -= 0.3 * X.T @ back; b1 -= 0.3 * back.sum(0)

steer = inner(X[y == 8]).mean(0) - inner(X[y == 3]).mean(0)
read = lambda digit, strength: ((inner(test_X[test_y == digit]) + strength * steer) @ W2 + b2).argmax(1)
print("strength   3s read as 8   0s still read as 0")
for strength in (0, 0.5, 1, 2, 4):
    print(f"{strength:8} {np.mean(read(3, strength) == 8):14.0%} {np.mean(read(0, strength) == 0):20.0%}")
```

```output
strength   3s read as 8   0s still read as 0
       0             0%                  96%
     0.5            38%                  96%
       1            92%                  93%
       2           100%                  69%
       4            95%                   0%
```

At strength 1, nearly every 3 is read as an 8, and 0s are hardly disturbed. At 2, 0s begin to suffer. At 4 the network is broken: everything is swept along.

That is what steering is like in large models too. There is a **useful range**. Too little does nothing, and too much turns a model that should be cheerful into one that answers every question with "wonderful wonderful".

## In language models

The same subtraction has been used to make models more or less [cheerful, or to change their subject](https://arxiv.org/abs/2308.10248) (2023), and for more serious purposes. [Arditi and others](https://arxiv.org/abs/2406.11717) (2024) looked at 13 open chat models and found that **refusing** a harmful request hangs largely on a single direction. Add it, and the model refuses harmless requests. Remove it, and the model no longer refuses at all.

That finding has two edges. It shows that steering can reach something as abstract as a decision to refuse. It also shows how thin the safety layer is in a model whose weights anyone can download.

## What it is good for

* **Testing an explanation.** If you claim a direction stands for "politeness", push on it. If the output does not change, your explanation is wrong. This is its most solid use.
* **Watching.** Instead of pushing, measure how far along a direction the model is, and raise an alarm.
* **Quick adjustment** of tone without training, and with a dial. In practice a prompt is easier and often works as well, so compare with one first.

## Where it misleads

* **Groups that differ in two ways.** If your polite sentences are also longer, you have found a mixture of polite and long. Keep everything else equal.
* **Side effects.** Directions are not perfectly separate. Test abilities you did not mean to touch.
* **Not every idea is one direction.** Some are spread out or curved, and subtraction finds nothing useful.
* **Access.** You need the model's insides, so it works on models you run, not through an ordinary API.

## Practise

<details><summary>You make a "French" vector from French and English sentences on different subjects. What is wrong?</summary>
The difference mixes language and subject. Use translations of the same sentences.
</details>

<details><summary>How does steering differ from fine-tuning?</summary>
Fine-tuning changes the weights for good. Steering adds something to the activity while the model runs, and can be turned off or adjusted at once.
</details>

## Key terms

* **Steering vector:** a direction added to a model's inner activity to change its behaviour.
* **Activation:** the numbers inside a network while it processes an input.
