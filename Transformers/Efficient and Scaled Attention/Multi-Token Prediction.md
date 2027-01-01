A language model is trained to guess the **next** word and nothing further. **Multi-token prediction** asks it to guess the next several. It learns to look ahead, and it can write faster.

**You need:** [[Speculative Decoding]] and [[Assembling One Transformer Block]].

## Training with a longer view

Consider "The capital of France is". To guess one word ahead, a model at "capital" only needs to know that "of" tends to follow. Ask it for the next **four** words and "of" is no longer enough: it must already be thinking about which country.

So we add a few small extra heads to the model. At every position, the first head predicts word +1, the second word +2, and so on. All share the large body beneath them, and all their errors push on it. The body is rewarded for having a **plan**.

[Gloeckle and others](https://arxiv.org/abs/2404.19737) (2024) reported better results, above all on code, where a line's beginning commits you to its end, and more so for larger models. [DeepSeek-V3](https://arxiv.org/abs/2412.19437) (2024) used a version in which each extra head also sees the guess of the one before.

After training, the extra heads can simply be thrown away. What remains is an ordinary model, trained better.

## Or keep them, and write faster

Usually each word costs one full pass through the model. With extra heads, a single pass also gives **drafts** of the words after it. The next pass checks all the drafts at once. Right ones are kept, and at the first wrong one the rest are dropped.

This is [[Speculative Decoding]], with the draft coming from the model itself and not from a second, smaller model. Because every draft is checked, the text is **the same** as the model would have written alone.

How much faster depends on how often the drafts are right:

```python
def words_per_pass(p, drafts):
    """One sure word, plus each draft that is right, provided all before it were."""
    return 1 + sum(p ** k for k in range(1, drafts + 1))

print("drafts right   1 draft   2 drafts   3 drafts   8 drafts")
for p in (0.9, 0.7, 0.4):
    print(f"{p:11.0%}" + "".join(f"{words_per_pass(p, d):10.2f}" for d in (1, 2, 3, 8)))
```

```output
drafts right   1 draft   2 drafts   3 drafts   8 drafts
        90%      1.90      2.71      3.44      6.13
        70%      1.70      2.19      2.53      3.20
        40%      1.40      1.56      1.62      1.67
```

(Assuming each draft is right with the same chance, which is kind: later ones are harder.)

Read the last row. When drafts are right 40% of the time, going from 3 drafts to 8 gains almost nothing, since the chain nearly always breaks earlier. The extra checks are wasted work. This is why models use one to three extra heads and not twenty.

It also explains why the speed-up you see **depends on the text**. Boilerplate code, where the next words are obvious, flies. A poem does not.

## Where it helps, and where it does not

* **One user, one fast answer:** helps a great deal. The machine was mostly waiting for memory, and checking three words costs hardly more than one.
* **A server full of requests:** helps less. The machine is already busy, and wrong drafts take time from other users.
* **Quality:** the gain is from *training* this way. Using the heads for speed changes nothing in what is written.

## Practise

<details><summary>With drafts right 70% of the time and 2 drafts, how many words does a pass give on average?</summary>
1 + 0.7 + 0.49 = 2.19.
</details>

<details><summary>Why might predicting four words ahead give a better model even if you only use one?</summary>
To do it, the shared body must represent where the sentence is going, and not only what word fits next.
</details>

## Key terms

* **Multi-token prediction:** training extra heads to predict several words ahead.
* **Draft:** a guessed word that still has to be checked by the model.
