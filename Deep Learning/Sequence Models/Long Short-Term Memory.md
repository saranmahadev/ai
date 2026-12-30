An **LSTM** keeps a second memory, the **cell state**, which changes only by forgetting a fraction and adding something new. Gates decide both.

**You need:** [[Backpropagation Through Time]] and [[The Artificial Neuron and Activation Functions]].

## The conveyor belt

Think of the cell state as a belt running through time. At each step the forget gate can remove some of what is on it, the input gate can place something new, and nothing else touches it. What is not forgotten arrives unchanged.

## The equations

Each gate is a sigmoid of the input and previous state, between 0 and 1.

$$c_t = f_t\odot c_{t-1} + i_t\odot g_t,\qquad h_t = o_t\odot\tanh(c_t)$$

f forgets, i admits new content g, and o decides what to show.

```bench
id: lstm-gates
title: Open and close the gates
fallback: Set the forget, input and output gates and watch the cell and hidden state respond.
```

## Why gradients survive

Along the cell state the backward factor is just f, with no weight matrix and no squashing. With f near 1, information and gradient pass many steps almost unchanged.

```python
for f in (0.5, 0.99, 1.0):
    print(f"forget gate {f}: share left after 100 steps {f ** 100:.3g}")
```

```output
forget gate 0.5: share left after 100 steps 7.89e-31
forget gate 0.99: share left after 100 steps 0.366
forget gate 1.0: share left after 100 steps 1
```

## Reading the forget gate

The share surviving 100 steps is the gate value to the power 100. At 0.5 it is 7.89e-31, at 0.99 still 0.366, at 1 everything. The gate is not fixed: the network learns, per number and per step, whether to keep or discard.

## The test that matters

The **adding problem**: each step gives a number and a marker, and the network must output the sum of the two marked numbers. It has to store a value, ignore everything until the second mark, then add. Always answering 1 scores a squared error of about 0.17.

```python
import numpy as np

def adding_task(cell, T, steps=1500, H=32, seed=0):
    """Each step gives a number and a marker. Output the sum of the two marked numbers."""
    rng = np.random.default_rng(seed)
    gates = 4 if cell == "lstm" else 1
    W = rng.normal(0, 1 / np.sqrt(H + 2), (gates * H, H + 2))
    for g in range(gates):                                  # recurrent part starts near orthogonal
        W[g * H:(g + 1) * H, 2:] = np.linalg.qr(rng.normal(size=(H, H)))[0]
    b = np.zeros(gates * H)
    if cell == "lstm":
        b[:H] = 3.0                                         # start by remembering
    V, c0 = rng.normal(0, 0.2, (H, 1)), np.ones(1)
    params = [W, b, V, c0]
    m, v = [0 * p for p in params], [0 * p for p in params]
    sig = lambda z: 1 / (1 + np.exp(-np.clip(z, -30, 30)))

    def forward(X):
        h, c, cache = np.zeros((len(X), H)), np.zeros((len(X), H)), []
        for t in range(T):
            a = np.concatenate([X[:, t], h], axis=1)
            z = a @ W.T + b
            if cell == "lstm":
                f, i, o = sig(z[:, :H]), sig(z[:, H:2 * H]), sig(z[:, 2 * H:3 * H])
                g = np.tanh(z[:, 3 * H:])
                c_new = f * c + i * g
                h = o * np.tanh(c_new)
                cache.append((a, f, i, o, g, c, c_new))
                c = c_new
            else:
                h = np.tanh(z)
                cache.append((a, h))
        return h @ V + c0, h, cache

    def batch(n):
        X = np.zeros((n, T, 2))
        X[:, :, 0] = rng.random((n, T))
        first, second = rng.integers(0, T // 10 + 1, n), rng.integers(T // 2, T, n)
        X[np.arange(n), first, 1] = X[np.arange(n), second, 1] = 1
        y = X[np.arange(n), first, 0] + X[np.arange(n), second, 0]
        return X, y[:, None]

    for step in range(1, steps + 1):
        X, y = batch(20)
        out, h, cache = forward(X)
        d = 2 * (out - y) / y.size
        gW, gb = np.zeros_like(W), np.zeros_like(b)
        grads = [gW, gb, h.T @ d, d.sum(0)]
        dh, dc = d @ V.T, np.zeros((len(y), H))
        for t in range(T - 1, -1, -1):
            if cell == "lstm":
                a, f, i, o, g, c_prev, c_new = cache[t]
                th = np.tanh(c_new)
                dc = dc + dh * o * (1 - th ** 2)
                dz = np.concatenate([dc * c_prev * f * (1 - f), dc * g * i * (1 - i),
                                     dh * th * o * (1 - o), dc * i * (1 - g ** 2)], axis=1)
                dc = dc * f
            else:
                a, h_t = cache[t]
                dz = dh * (1 - h_t ** 2)
            gW += dz.T @ a
            gb += dz.sum(0)
            dh = dz @ W[:, 2:]
        norm = np.sqrt(sum(np.sum(g ** 2) for g in grads))
        for k, (p, g) in enumerate(zip(params, grads)):
            g = g * min(1, 1 / (norm + 1e-9))
            m[k] = 0.9 * m[k] + 0.1 * g
            v[k] = 0.999 * v[k] + 0.001 * g * g
            p -= 0.01 * (m[k] / (1 - 0.9 ** step)) / (np.sqrt(v[k] / (1 - 0.999 ** step)) + 1e-8)
    X, y = batch(1000)
    return np.mean((forward(X)[0] - y) ** 2)

for T in (10, 50):
    print(f"T={T:2}:  plain RNN {adding_task('rnn', T):.3f}   LSTM {adding_task('lstm', T):.3f}   (guessing: 0.17)")
```

```output
T=10:  plain RNN 0.006   LSTM 0.000   (guessing: 0.17)
T=50:  plain RNN 0.168   LSTM 0.000   (guessing: 0.17)
```

At 10 steps both learn it. At 50 the plain network is no better than guessing, although it started from a favourable initialisation.

A large starting forget bias helps: the network begins by remembering.

Sources: Hochreiter and Schmidhuber, [Long Short-Term Memory](https://doi.org/10.1162/neco.1997.9.8.1735) (1997); the forget gate was added by Gers and others (2000).

## Practise

<details><summary>What does f = 1, i = 0 do?</summary>
Keeps the memory exactly and ignores the input.
</details>

## Key terms

* **Cell state:** the LSTM's long-term memory.
* **Gate:** a value in [0, 1] that scales a signal.
