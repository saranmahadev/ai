Language models read tokens from a list. Sound is 24,000 numbers a second. A **neural codec** stands between the two: it turns sound into a short row of tokens, and turns the tokens back into sound that is hard to tell from the original.

**You need:** [[Vocoders and Neural Audio Synthesis]] and [[Competitive Learning and Vector Quantization]].

## Three parts

1. An **encoder** network shrinks the sound. Each vector it puts out stands for a short moment, about a seventy-fifth of a second.
2. A **quantizer** replaces each vector by the nearest entry in a learned list. The number of that entry is the token.
3. A **decoder** network turns the entries back into sound.

All three are trained together: the sound that comes out should match the sound that went in, and a second network tries to hear the difference, as in [[Generative Adversarial Networks]].

## One list is not enough

How long must the list be? With 1,024 entries a token is 10 bits. Good speech needs something like 60 bits for each moment, and a list for that would need 2⁶⁰ entries. No one can store it, let alone learn it.

The way out is to do it in **rounds**. Find the nearest entry. Subtract it. What is left over, the **residual**, is described by a second list, and what is left of that by a third.

![Three rounds in a row. Each finds the best entry for what the round before left over, and contributes one code.](_figures/residual.svg)

Six lists of 1,024 entries can name 2⁶⁰ different combinations, and store only 6,144 entries.

```python
import numpy as np
rng = np.random.default_rng(0)
mix = rng.normal(size=(8, 8))
data = rng.normal(size=(6000, 8)) @ mix                     # stand-in for encoder outputs
train, test = data[:5000], data[5000:]

def nearest(x, book):
    return ((x[:, None] - book[None]) ** 2).sum(-1).argmin(1)

def learn_list(x, size=64, rounds=15):                       # k-means
    book = x[rng.choice(len(x), size, replace=False)].copy()
    for _ in range(rounds):
        a = nearest(x, book)
        for j in range(size):
            if (a == j).any():
                book[j] = x[a == j].mean(0)
    return book

left_train, left_test, total = train, test, (test ** 2).mean()
print("rounds  bits per vector  entries stored  error left")
for r in range(1, 7):
    book = learn_list(left_train)
    left_train = left_train - book[nearest(left_train, book)]
    left_test = left_test - book[nearest(left_test, book)]
    print(f"{r:4} {6 * r:12} {64 * r:16} {(left_test ** 2).mean() / total:14.1%}")
```

```output
rounds  bits per vector  entries stored  error left
   1            6               64          21.2%
   2           12              128           7.4%
   3           18              192           3.1%
   4           24              256           1.4%
   5           30              320           0.7%
   6           36              384           0.4%
```

Every round removes a good part of what the last one left. One single list with 36 bits would need 69 billion entries.

There is a second advantage. The first codes matter most, so you can **drop the later ones** when the connection is slow. The sound gets rougher, and does not break off.

## The numbers of a real one

```python
frames, lists, bits = 75, 8, 10                     # EnCodec at 24 kHz, in its 6 kbit/s setting
codec, raw = frames * lists * bits, 24000 * 16
print(f"raw sound {raw / 1000:.0f} kbit/s, codec {codec / 1000:.0f} kbit/s: {raw // codec} times smaller")
print(f"tokens per second: {frames * lists}, for ten seconds: {frames * lists * 10:,}")
```

```output
raw sound 384 kbit/s, codec 6 kbit/s: 64 times smaller
tokens per second: 600, for ten seconds: 6,000
```

The figures are those of EnCodec ([Défossez and others, 2022](https://arxiv.org/abs/2210.13438)). SoundStream ([2021](https://arxiv.org/abs/2107.03312)) introduced the layout. Its authors reported that it sounded better at 3 kbit/s than the widely used Opus format at 12.

## Why generators love them

Once sound is a row of tokens, everything built for text applies. A model can continue speech, read a text aloud in a given voice, or compose, by **predicting the next token** ([[Text-to-Speech Pipelines]], [[Music Generation]]).

The snag is the count: 600 tokens a second here, where speech has three words a second. So models predict the lists of one moment partly in parallel, or predict the first list with a large model and the finer ones with a small one.

## Where it falls short

* **It only knows what it heard in training.** A codec trained on speech mangles music and birdsong.
* **Small errors become audible in the generator.** What the codec cannot reproduce, no model built on it can produce.
* **Sounding good is not the same as saying the right thing.** At very low rates a codec can turn a mumbled word into a clear but different one. That matters in court or in a hospital.

## Practise

<details><summary>A codec uses 50 moments a second and 4 lists of 2,048 entries. How many bits per second?</summary>
2,048 = 2¹¹, so 50 × 4 × 11 = 2,200 bits per second.
</details>

<details><summary>Why subtract in each round, and not simply use four lists side by side on the same vector?</summary>
Four lists for the same vector would all choose nearly the same entry, and say the same thing four times. Each round must describe what is still missing.
</details>

## Key terms

* **Neural codec:** networks that compress a signal into tokens and restore it.
* **Residual quantization:** describing a vector in rounds, each coding what the previous rounds left over.
