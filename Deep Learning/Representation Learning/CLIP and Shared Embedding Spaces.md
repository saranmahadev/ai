Put images and text into **one** vector space, so that a picture and its caption lie close. Then words can classify images never labelled for that class.

**You need:** [[Contrastive Learning]] and [[Word Embeddings]].

![An image encoder and a text encoder map into one space where matching pairs are close.](_figures/clip.svg)

## Why this changes what a classifier is

An ordinary classifier has a fixed list of outputs. Here the "classes" are just sentences, so a new class is added by writing its name.

## The idea

[CLIP](https://arxiv.org/abs/2103.00020) (Radford and others, 2021) trained two encoders on 400 million image–caption pairs: in each batch, each image must pick out its own caption and each caption its own image.

## A tiny one

Images of coloured shapes, captions of two words. Four combinations are never shown.

```python
import numpy as np
rng = np.random.default_rng(0)
COLOURS = {"red": (1, 0, 0), "green": (0, 1, 0), "blue": (0, 0, 1), "yellow": (1, 1, 0)}
SHAPES = {"square": lambda r, c: max(abs(r), abs(c)) <= 2, "cross": lambda r, c: (r == 0 or c == 0) and max(abs(r), abs(c)) <= 2,
          "diamond": lambda r, c: abs(r) + abs(c) <= 2, "ring": lambda r, c: max(abs(r), abs(c)) == 2}
pairs = [(c, s) for c in COLOURS for s in SHAPES]
held_out = [("red", "ring"), ("green", "square"), ("blue", "cross"), ("yellow", "diamond")]
seen = [p for p in pairs if p not in held_out]
words = list(COLOURS) + list(SHAPES)

def image(colour, shape):
    img = np.zeros((8, 8, 3))
    r0, c0 = rng.integers(2, 6, 2)
    for r in range(8):
        for c in range(8):
            if SHAPES[shape](r - r0, c - c0):
                img[r, c] = COLOURS[colour]
    return (img + rng.normal(0, 0.1, img.shape)).ravel()

def caption(colour, shape):
    return np.array([w in (colour, shape) for w in words], float)
```

```python
def layers(*sizes):
    return [[rng.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b)] for a, b in zip(sizes, sizes[1:])]

def encode(net, x):
    hs = [x]
    for i, (W, b) in enumerate(net):
        z = hs[-1] @ W + b
        hs.append(z if i == len(net) - 1 else np.maximum(z, 0))
    z = hs[-1]
    return z / np.linalg.norm(z, axis=1, keepdims=True), hs

def update(net, hs, du, lr=0.3):
    z = hs[-1]
    n = np.linalg.norm(z, axis=1, keepdims=True)
    u = z / n
    d = (du - u * np.sum(du * u, axis=1, keepdims=True)) / n      # through the normalisation
    for i in range(len(net) - 1, -1, -1):
        W, b = net[i]
        gW, gb = hs[i].T @ d, d.sum(0)
        if i:
            d = (d @ W.T) * (hs[i] > 0)
        W -= lr * gW
        b -= lr * gb

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

img_net, txt_net, tau, n = layers(192, 128, 32), layers(8, 32), 0.1, len(seen)
for _ in range(3000):
    batch = [seen[i] for i in rng.permutation(n)]
    ui, hi = encode(img_net, np.array([image(*p) for p in batch]))
    ut, ht = encode(txt_net, np.array([caption(*p) for p in batch]))
    S = ui @ ut.T / tau
    G = ((softmax(S) - np.eye(n)) + (softmax(S.T) - np.eye(n)).T) / (2 * n * tau)   # both directions
    update(img_net, hi, G @ ut)
    update(txt_net, ht, G.T @ ui)

prompts, _ = encode(txt_net, np.array([caption(*p) for p in pairs]))

def accuracy(group, each=100):
    right = 0
    for p in group:
        u, _ = encode(img_net, np.array([image(*p) for _ in range(each)]))
        right += sum(pairs[i] == p for i in (u @ prompts.T).argmax(1))
    return right / (each * len(group))

print(f"seen pairs {accuracy(seen):.2f}   never-seen pairs {accuracy(held_out):.2f}   chance {1 / len(pairs):.2f}")
```

```output
seen pairs 1.00   never-seen pairs 0.64   chance 0.06
```

The model chooses among all 16 captions, including pairs it never saw. It manages those far above chance but far below the seen ones: composing known parts is possible, and not automatic.

## Reading the three numbers

Seen colour-shape pairs are matched every time. Pairs never shown, such as a colour and shape combined for the first time, are matched 0.64 of the time, against 0.06 by chance. The model learned colour and shape partly as separate things, and only partly.

## Zero-shot classification

To classify with real CLIP, embed "a photo of a {label}" for each label and take the closest. No training for the new task.

## Uses and limits

Image search by text, guiding image generators, and the vision side of many multimodal models. Limits: weak at counting, spatial relations and fine detail, and it inherits the biases of web captions. [SigLIP](https://arxiv.org/abs/2303.15343) replaces the softmax with a sigmoid per pair.

## Practise

<details><summary>Why does a larger batch help?</summary>
Each image must be told apart from more captions, a harder and more informative test.
</details>

## Key terms

* **Zero-shot:** performing a task without training examples for it.
