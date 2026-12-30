The reverse task: audio in, text out. The difficulty is that audio has many frames per letter, and nothing says which frame belongs to which.

**You need:** [[Sound as a Signal]].

## The alignment problem

A second of speech may be 100 frames for a dozen letters. Labelling which frame belongs to which letter by hand is impractical, so the training method sums over all the ways it could be.

## CTC: collapse the frames

The network predicts a symbol, or a **blank**, for every frame. Then merge repeats and remove blanks:

```python
def collapse(path, blank="-"):
    out, previous = [], None
    for s in path:
        if s != previous and s != blank:
            out.append(s)
        previous = s
    return "".join(out)

print(collapse("hh-e-ll-ll-ooo"))
print(collapse("hhellooo"), "← without a blank between them, the two l's merge")
```

```output
hello
helo ← without a blank between them, the two l's merge
```

Training adds up the probability of **every** path that collapses to the right text, so no alignment has to be labelled (Graves and others, 2006).

## The other approach

An encoder–decoder reads the spectrogram and writes text with attention. [Whisper](https://arxiv.org/abs/2212.04356) (2022) does this, trained on a very large amount of weakly labelled audio.

## Reading the collapse

With a blank between them, the two l's survive: "hello". Without it they merge into "helo". The blank's job is to separate repeated letters, and to say "nothing new here".

## Measuring it

**Word error rate** counts substitutions, insertions and deletions:

```python
def wer(reference, hypothesis):
    r, h = reference.split(), hypothesis.split()
    d = list(range(len(h) + 1))
    for i, word in enumerate(r, 1):
        previous, d[0] = d[0], i
        for j, other in enumerate(h, 1):
            previous, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, previous + (word != other))
    return d[-1] / len(r)

print(f"{wer('turn the lights off', 'turn lights of'):.2f}")
```

```output
0.50
```

## Reading the error rate

0.50 means half as many word errors as there are words in the reference. It counts every word equally: missing "not" costs the same as missing "the", although one reverses the meaning. It can exceed 1 when the system inserts many extra words. Read samples of the errors as well as the number.

## Limits

Accuracy varies with accent, noise and language, so measure it for your users. Generative recognisers can also **invent** text during silence or noise.

## Practise

<details><summary>Can word error rate exceed 1?</summary>
Yes, if there are many inserted words.
</details>

## Key terms

* **CTC:** connectionist temporal classification.
