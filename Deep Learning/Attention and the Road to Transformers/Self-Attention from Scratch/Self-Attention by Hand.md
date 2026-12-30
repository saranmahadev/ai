Here one [[Self-Attention from Scratch|self-attention]] layer is worked through on three words with numbers small enough to check on paper. Follow it once and the formula stops being a symbol.

**You need:** [[Self-Attention from Scratch]].

## The setup

The sentence is "the cat sat". Each word gets a vector of two numbers, and three small matrices turn it into a query, a key and a value. A real model learns those matrices and uses hundreds of numbers per word; these were chosen by hand so the arithmetic stays visible.

![Each word's vector is turned into a query, keys and values. The query of one word is compared with every key, the scores become weights, and the weights mix the values into that word's output.](_figures/attention-by-hand.svg)

## One word, step by step

We compute the new vector for "the".

```python
import numpy as np

words = ["the", "cat", "sat"]
X = np.array([[1., 0.], [0., 2.], [1., 1.]])          # one row per word
Wq = np.array([[0., 1.], [1., 0.]])
Wk = np.array([[1., 0.], [0., 1.]])
Wv = np.array([[2., 0.], [0., 1.]])
Q, K, V = X @ Wq, X @ Wk, X @ Wv
for name, M in (("Q", Q), ("K", K), ("V", V)):
    print(name, M.astype(int).tolist())
raw = Q[0] @ K.T
print("raw scores for 'the':", raw.astype(int).tolist())
scaled = raw / np.sqrt(2)
print("after dividing by sqrt(2):", np.round(scaled, 3).tolist())
e = np.exp(scaled)
print("e to each score:", np.round(e, 3).tolist(), " total", round(float(e.sum()), 3))
w = e / e.sum()
print("weights:", np.round(w, 3).tolist())
for word, share, value in zip(words, w, V):
    print(f"  {share:.3f} x value of {word:4}{value.astype(int).tolist()} = {np.round(share * value, 3).tolist()}")
print("output for 'the':", np.round(w @ V, 3).tolist())
```

```output
Q [[0, 1], [2, 0], [1, 1]]
K [[1, 0], [0, 2], [1, 1]]
V [[2, 0], [0, 2], [2, 1]]
raw scores for 'the': [0, 2, 1]
after dividing by sqrt(2): [0.0, 1.414, 0.707]
e to each score: [1.0, 4.113, 2.028]  total 7.141
weights: [0.14, 0.576, 0.284]
  0.140 x value of the [2, 0] = [0.28, 0.0]
  0.576 x value of cat [0, 2] = [0.0, 1.152]
  0.284 x value of sat [2, 1] = [0.568, 0.284]
output for 'the': [0.848, 1.436]
```

Read it in order:

1. **Compare.** The query of "the" is (0, 1). Its dot product with the three keys gives 0, 2 and 1. The key of "cat" matches best.
2. **Scale.** Divide by √2, the square root of the key width.
3. **Exponentiate.** This makes every score positive and widens the gaps: 1, 4.1 and 2.0.
4. **Normalise.** Divide by their total, 7.14. The weights now add to 1.
5. **Mix.** Take that share of each value and add them up.

The result, (0.848, 1.436), is the new vector for "the". More than half of it came from "cat".

## All three words at once

Nothing about "the" was special. Doing the same for every query is one matrix product.

```python
def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

A = softmax(Q @ K.T / np.sqrt(2))
print(np.round(A, 3))
print(np.round(A @ V, 3))
```

```output
[[0.14  0.576 0.284]
 [0.446 0.108 0.446]
 [0.198 0.401 0.401]]
[[0.848 1.436]
 [1.783 0.663]
 [1.198 1.203]]
```

The first row is the calculation above. "cat" splits its attention between "the" and "sat" and gives itself little, which is allowed: a word need not attend to itself.

## What the matrices control

The weights came from the query matrix, so changing it changes where "the" looks.

```python
def look(Wq):
    return np.round(softmax((X[0] @ Wq) @ K.T / np.sqrt(2)), 2).tolist()

print("as above        ", look(Wq))
print("identity Wq     ", look(np.eye(2)))
print("5 times stronger", look(5 * Wq))
```

```output
as above         [0.14, 0.58, 0.28]
identity Wq      [0.4, 0.2, 0.4]
5 times stronger [0.0, 0.97, 0.03]
```

With the identity the query matches "the" and "sat" equally. Multiplying the matrix by 5 makes the scores large and the choice nearly all-or-nothing. Training adjusts these numbers, a little at a time, until the places a word looks are the places that help predict the text.

## Two mistakes that run without errors

Masking must happen **before** the softmax. Setting weights to zero afterwards leaves rows that no longer add to 1.

```python
mask = np.triu(np.ones((3, 3), dtype=bool), k=1)
S = Q @ K.T / np.sqrt(2)
right = softmax(np.where(mask, -np.inf, S))
wrong = np.where(mask, 0, softmax(S))
print("mask before softmax, row sums:", np.round(right.sum(1), 3).tolist())
print("zero after softmax, row sums: ", np.round(wrong.sum(1), 3).tolist())
```

```output
mask before softmax, row sums: [1.0, 1.0, 1.0]
zero after softmax, row sums:  [0.14, 0.554, 1.0]
```

The output of the first word would be shrunk to a seventh of its size, with no warning from the code. A second trap: without position information, two identical words cannot be told apart.

```python
same = np.array([[1., 0.], [0., 2.], [1., 0.]])       # first and third word identical
A2 = softmax((same @ Wq) @ (same @ Wk).T / np.sqrt(2))
out = A2 @ (same @ Wv)
print("identical words, identical outputs:", np.allclose(out[0], out[2]))
```

```output
identical words, identical outputs: True
```

In "the cat saw the dog", both occurrences of "the" would come out identical. [[Positional Encoding]] is what separates them.

## Where the picture misleads

* A weight says where information was **taken from**, not why the model reached its answer. Later layers can ignore or transform what was mixed in.
* Softmax never gives exactly zero, and the weights must add to 1. A word with nothing relevant to look at still has to spread its attention somewhere.
* The table has one entry for every pair of words, so doubling the text makes four times as many.

## Practise

<details><summary>In the weights for "the", which word would gain if the value of "cat" were changed to (0, 100)?</summary>
None. Weights come from queries and keys only. The output of "the" changes a great deal, but the weights stay 0.14, 0.576 and 0.284.
</details>

<details><summary>Why does adding the same number to all three raw scores leave the weights unchanged?</summary>
Each exponential is multiplied by the same factor, which cancels when you divide by the total.
</details>

## Key terms

* **Attention weight:** the share of one position's value that goes into another's output.
