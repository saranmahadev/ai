import numpy as np

def train(lr=0.3, scale=1.0, shuffle_labels=False, n=300, steps=300, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, 2)); y = (np.sum(X ** 2, axis=1) < 1.4).astype(float)[:, None]
    if shuffle_labels:
        y = rng.permutation(y)
    sizes = [2, 16, 16, 1]
    W = [rng.normal(0, scale * np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    B = [np.zeros(b) for b in sizes[1:]]
    losses = []
    for step in range(steps):
        hs = [X]
        for i in range(3):
            z = hs[-1] @ W[i] + B[i]
            hs.append(np.maximum(z, 0) if i < 2 else z)
        z = hs[-1]
        losses.append(float(np.mean(np.maximum(z, 0) - z * y + np.log1p(np.exp(-np.abs(z))))))
        d = (1 / (1 + np.exp(-np.clip(z, -500, 500))) - y) / n
        for i in range(2, -1, -1):
            gW, gB = hs[i].T @ d, d.sum(axis=0)
            if i:
                d = (d @ W[i].T) * (hs[i] > 0)
            W[i] -= lr * gW; B[i] -= lr * gB
    return losses
