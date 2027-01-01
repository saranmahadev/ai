Attention remembers every word exactly and pays for it with memory that grows for ever. A recurrent layer keeps a notebook of **fixed size** and forgets some things. **Hybrid** models use mostly notebooks, and a few layers of full attention to look up what the notebooks lost.

**You need:** [[State-Space Models and Mamba]], [[Linear Attention Approximations]] and [[KV-Caching for Autoregressive Inference]].

*Last reviewed January 2027.*

## Two kinds of memory

Think of reading a long novel. Mostly you carry a general sense of the story: who is who, what just happened. It does not grow with each page. Now and then you need an exact sentence, and you leaf back.

* **Full attention** is leafing back. Nothing is lost, and every step gets slower and bigger as the text grows.
* **A recurrent layer** is the general sense. Its memory is a fixed block of numbers, updated at each word.

In agents that work for hours, with files, logs and results piling up, most of what is read never needs exact recall. Paying full price for all of it is wasteful.

## A notebook that can be corrected

How good can a fixed-size memory be? Picture it as a matrix in which pairs are stored: a key ("the user's city") and a value ("Pune"). The simplest rule just **adds** each new pair on top of the old. A better one first looks up what the memory says now, and writes only the **difference**.

```python
import numpy as np
r = np.random.default_rng(0)
size = 32
def vectors(n):
    v = r.normal(size=(n, size))
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def add(M, key, value):      return M + np.outer(value, key)
def correct(M, key, value):  return M + np.outer(value - M @ key, key)      # write only what is wrong

values, keys = vectors(200), vectors(4)
for name, write in (("add", add), ("correct", correct)):
    M, now = np.zeros((size, size)), {}
    order = np.random.default_rng(1)
    for _ in range(60):                                                     # 4 facts, updated 60 times in all
        k, v = order.integers(4), order.integers(200)
        M, now[k] = write(M, keys[k], values[v]), v
    right = sum(int(np.argmax(values @ (M @ keys[k]))) == v for k, v in now.items())
    print(f"{name:8} current value right for {right} of {len(now)} facts")
```

```output
add      current value right for 0 of 4 facts
correct  current value right for 4 of 4 facts
```

When facts **change**, adding leaves every old value in the pile, and the answer is mud. Correcting replaces the old with the new. This rule is called the **delta rule**. Joined with a gate that can wipe the page clean, it gives the [Gated DeltaNet](https://arxiv.org/abs/2412.06464) layer (2024) found in several recent hybrids.

But a fixed notebook has an end:

```python
for n in (8, 32, 128):
    keys, vals = vectors(n), vectors(n)
    M = np.zeros((size, size))
    for k, v in zip(keys, vals):
        M = correct(M, k, v)
    found = (keys @ M.T @ vals.T).argmax(1) == np.arange(n)
    print(f"{n:3} facts stored in a {size} x {size} memory: {found.mean():4.0%} recalled, the latest 8: {found[-8:].mean():.0%}")
```

```output
  8 facts stored in a 32 x 32 memory: 100% recalled, the latest 8: 100%
 32 facts stored in a 32 x 32 memory:  75% recalled, the latest 8: 100%
128 facts stored in a 32 x 32 memory:  19% recalled, the latest 8: 100%
```

Eight facts are safe. At 128, recent ones are perfect and most old ones are gone. No rule escapes this: a fixed space holds a fixed amount.

## So keep a few layers that never forget

A hybrid stacks, for example, three recurrent layers and then one of full attention, over and over. The cache shrinks to about a quarter, since only the attention layers need one. And exact recall survives, because *some* layers can still leaf back.

[Jamba](https://arxiv.org/abs/2403.19887) (2024) showed the mixture at scale, with [Mamba](https://arxiv.org/abs/2312.00752) layers. [Kimi Linear](https://arxiv.org/abs/2510.26692) (2025) reported doing better than full attention in like-for-like tests. In 2026 such designs became common: one [survey of the year's open models](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026) counts 40% of those released in its second half.

## Where it can go wrong

* **Needle in a haystack.** A phone number mentioned once, 100,000 words ago, is exactly what a notebook drops. Test that, not only average quality.
* **Copying and quoting** lean on exact recall, and so does code that refers to a name defined far back.
* **Tools that assume a cache.** Reusing a shared beginning of a prompt is simple with a KV cache: cut it at the right word. A recurrent memory cannot be cut back to an earlier point. It has to be saved there in advance.

Another route to the same goal keeps attention but looks only at some words: the latest few thousand ([[Sparse and Local (Windowed) Attention]]), or those a small scoring module picks out.

## Practise

<details><summary>Why does a hybrid not use recurrent layers alone?</summary>
A fixed-size memory must forget. The attention layers keep exact access to everything for the cases that need it.
</details>

<details><summary>A user changes their delivery address three times in a chat. Which memory rule copes, and why?</summary>
The correcting one. It removes the old value as it writes the new; adding would blend all three.
</details>

## Key terms

* **Hybrid model:** one that mixes recurrent and full-attention layers.
* **Delta rule:** updating a memory by the difference between the new value and what it currently returns.
