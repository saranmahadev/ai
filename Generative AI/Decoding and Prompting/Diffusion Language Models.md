Ordinary language models write from left to right, one word at a time, and never go back. A **diffusion language model** starts with a page of blanks and fills them in **any order**, many at once, like someone doing a crossword.

**You need:** [[Diffusion Models]] and [[Greedy and Beam Search Decoding]].

*Last reviewed January 2027.*

## Noise, for words

Image diffusion adds a little noise to every pixel and learns to remove it. You cannot add "a little" to a word: there is nothing one per cent of the way from *cat* to *dog*.

So another way of destroying is used: **blanking out**. Hide some of the words, and train the network to restore them from those that are left. Going from no blanks to all blanks is the forward process. Writing is the way back: begin with everything blank and fill in, step by step.

[Austin and others](https://arxiv.org/abs/2107.03006) (2021) worked out the theory for data made of separate symbols. If the training sounds familiar, it is: BERT was trained by filling in blanks too. The difference is that here *every* amount of blanking is practised, up to a completely empty page, which is what makes it able to write.

## Fast, at a price

If one pass can fill several blanks, a page takes a few passes and not hundreds. What is the catch?

Take a tiny language of six letters in which each letter is nearly always followed by one of two others. Suppose a **perfect** model, which knows exactly how likely each letter is in each blank given what is already filled in. We vary only how many blanks it fills per step.

```python
import numpy as np
r = np.random.default_rng(0)
V, L = 6, 24
follow = np.full((V, V), 0.02)                                   # rare pairs
for i in range(V):
    follow[i, (i + 1) % V], follow[i, (i + 2) % V] = 0.6, 0.3     # the usual two
follow /= follow.sum(1, keepdims=True)
ahead = [np.linalg.matrix_power(follow, k) for k in range(L + 1)]

def chances(text, i):
    """Exact probabilities for blank i, given the nearest filled letters on both sides."""
    left = next((j for j in range(i - 1, -1, -1) if text[j] >= 0), None)
    right = next((j for j in range(i + 1, L) if text[j] >= 0), None)
    p = ahead[i - left][text[left]] if left is not None else np.ones(V)
    if right is not None:
        p = p * ahead[right - i][:, text[right]]
    return p / p.sum()

def write(steps):
    text = np.full(L, -1)
    for s in range(steps):
        blanks = np.flatnonzero(text < 0)
        chosen = r.choice(blanks, int(np.ceil(len(blanks) / (steps - s))), replace=False)
        letters = {i: r.choice(V, p=chances(text, i)) for i in chosen}       # all decided at the same moment
        for i, c in letters.items():
            text[i] = c
    return text

for steps in (1, 2, 4, 8, 24):
    odd = np.mean([follow[a, b] < 0.05 for _ in range(300) for t in [write(steps)] for a, b in zip(t, t[1:])])
    print(f"{steps:2} steps: {odd:4.0%} of neighbouring pairs are ones the language avoids")
```

```output
 1 steps:  67% of neighbouring pairs are ones the language avoids
 2 steps:  37% of neighbouring pairs are ones the language avoids
 4 steps:  20% of neighbouring pairs are ones the language avoids
 8 steps:  13% of neighbouring pairs are ones the language avoids
24 steps:   8% of neighbouring pairs are ones the language avoids
```

One blank per step gives 8%, which is exactly the language's own rate of rare pairs. Filling everything at once gives 67%: nonsense.

The model is perfect in every row. The fault is in choosing **at the same moment**. Two neighbouring blanks each pick something sensible, without knowing what the other is picking. "New ___ ___" may become "New York Zealand", when "York City" and "Zealand" were both fine on their own.

So the number of steps is a dial between speed and sense, as it is for images ([[Diffusion Sampling]]).

## What it is good at

* **Filling in the middle.** Text before and after is used equally. An ordinary model needs special training for that.
* **Speed on one answer,** when a few dozen passes replace hundreds.
* **Changing its mind.** Some versions may blank out a word again that now looks wrong. A left-to-right model is stuck with its first word.

## What holds it back

* It must usually decide the **length** in advance, or write in blocks.
* The great time-saver of ordinary models, the cache of everything already read, works only in part, because earlier words may still change.
* Years of tools and know-how have been built around left-to-right models.

[LLaDA](https://arxiv.org/abs/2502.09992) (2025) showed that an 8-billion-weight model trained this way could hold its own against a well-known ordinary one of the same size. Some fast commercial models followed. Yet at the end of 2026 the approach was [still not mainstream](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026). Treat it as a serious alternative with a particular strength, not as the next thing that replaces everything.

## Practise

<details><summary>Why can even a perfect blank-filler write nonsense in one step?</summary>
Each blank is filled without knowing what the others will become. Each choice is likely by itself, and the combination may not be.
</details>

<details><summary>For which task would you try one first: a chat reply, or repairing a missing paragraph in a contract?</summary>
The missing paragraph. Its length is roughly known, and the text on both sides matters.
</details>

## Key terms

* **Masked diffusion:** generating by filling in blanks over several steps.
* **Autoregressive model:** one that writes left to right, each word depending on those before.
