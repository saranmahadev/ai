"You shall know a word by the company it keeps" (J. R. Firth, 1957). Training vectors to predict a word's neighbours places words used alike near each other.

**You need:** [[Embeddings and Similarity Search]] and [[Sequence-to-Sequence Models]].

## Why negatives are needed

If training only pulled real neighbours together, the easiest solution would be to give every word the same vector. Pushing random pairs apart forces the vectors to differ.

## Skip-gram with negative sampling

For each real pair (word, neighbour), raise σ(u·v). For a few random "negative" words, lower it (Mikolov and others, [2013](https://arxiv.org/abs/1310.4546)).

```python
import numpy as np
rng = np.random.default_rng(0)
animals, foods = ["cat", "dog", "horse"], ["bread", "rice", "soup"]
sentences = []
for _ in range(1500):
    a, f = animals[rng.integers(3)], foods[rng.integers(3)]
    sentences.append([["the", a, "eats", f], ["a", a, "wants", f], ["cook", "the", f, "today"], ["the", a, "runs", "fast"]][rng.integers(4)])

words = sorted({w for s in sentences for w in s})
ix = {w: i for i, w in enumerate(words)}
pairs = np.array([(ix[s[i]], ix[s[j]]) for s in sentences for i in range(len(s)) for j in range(len(s)) if i != j and abs(i - j) <= 2])
freq = np.bincount(pairs[:, 1], minlength=len(words)) ** 0.75
freq = freq / freq.sum()

U, V = rng.normal(0, 0.1, (len(words), 12)), np.zeros((len(words), 12))
for _ in range(4000):
    batch = pairs[rng.integers(0, len(pairs), 64)]
    negatives = rng.choice(len(words), (64, 5), p=freq)
    targets = np.c_[batch[:, 1], negatives]
    labels = np.zeros((64, 6)); labels[:, 0] = 1
    u, v = U[batch[:, 0]], V[targets]
    err = 1 / (1 + np.exp(-np.einsum("bd,bkd->bk", u, v))) - labels
    np.add.at(U, batch[:, 0], -0.05 * np.einsum("bk,bkd->bd", err, v))
    np.add.at(V, targets, -0.05 * err[:, :, None] * u[:, None, :])

E = U / np.linalg.norm(U, axis=1, keepdims=True)
for w in ("cat", "bread", "eats"):
    order = np.argsort(-E @ E[ix[w]])[1:3]
    print(f"{w:6} nearest: " + ", ".join(f"{words[i]} {E[i] @ E[ix[w]]:.2f}" for i in order))
```

```output
cat    nearest: dog 0.97, horse 0.95
bread  nearest: soup 0.96, rice 0.92
eats   nearest: today 0.72, cook 0.68
```

Nobody said which words are animals; their contexts did.

## Reading the neighbours

"Cat" sits by "dog" and "horse", "bread" by "soup" and "rice", because they appear in the same frames. "Eats" has weaker neighbours, 0.72 and 0.68, including "today": words that merely occur nearby can also end up close. Similarity here means "used alike", which is not the same as "means the same": opposites such as hot and cold are often near each other.

## Related methods and limits

* **CBOW** predicts a word from its neighbours; **[GloVe](https://aclanthology.org/D14-1162/)** fits co-occurrence counts.
* Famous analogies (king − man + woman ≈ queen) work often but not reliably.
* Vectors absorb the biases of the text ([Bolukbasi and others, 2016](https://arxiv.org/abs/1607.06520)).
* One vector per word cannot separate the senses of "bank". **Contextual** representations from [[Transformers]] can.

## Practise

<details><summary>Why sample negatives instead of using a full softmax?</summary>
A softmax over a large vocabulary is far too costly for every pair.
</details>

## Key terms

* **Distributional hypothesis:** words in similar contexts have similar meanings.
