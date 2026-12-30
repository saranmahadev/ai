Music can be generated as **notes** or as **audio**. Both are sequences, so the familiar next-token machinery applies.

**You need:** [[Sound as a Signal]] and [[Constrained and Structured Generation]].

## Two representations, two strengths

Notes are compact and editable, and lose the sound of the performance. Audio keeps everything, at a cost of many more steps.

## Symbolic music

Generate a melody constrained to a scale, preferring small steps:

```python
import numpy as np
rng = np.random.default_rng(3)
scale = ["C", "D", "E", "F", "G", "A", "B"]
current, melody = 0, ["C"]
for _ in range(11):
    distance = np.abs(np.arange(7) - current)
    p = np.exp(-distance) * (distance > 0)          # near notes likelier, no repeats
    current = rng.choice(7, p=p / p.sum())
    melody.append(scale[current])
print(" ".join(melody))
```

```output
C D C E F D E F D E C D
```

Constraints keep it in key. They do not give it a theme or a form.

## Audio tokens

A neural codec compresses sound into a few tokens per frame. MusicGen uses 50 frames a second with 4 codebooks ([Copet and others, 2023](https://arxiv.org/abs/2306.05284)):

```python
frames, codebooks = 50, 4
print(f"{frames * codebooks} tokens per second; a 3-minute song: {frames * codebooks * 180:,} tokens")
print(f"against raw audio samples: {32000 * 180:,}")
```

```output
200 tokens per second; a 3-minute song: 36,000 tokens
against raw audio samples: 5,760,000
```

## Reading the counts

Codec tokens cut a three-minute song from 5,760,000 samples to 36,000 tokens, which is within reach of a Transformer's context. The melody above stays in key and wanders: each note is chosen from the last one, so nothing remembers the opening phrase or brings it back.

## Open problems

Long-range structure (verse and chorus returning), and questions of training data and imitation of artists, which are disputed in law and vary by country ([[Copyright and Training Data Provenance]]).

## Practise

<details><summary>What is easier to edit, symbolic or audio output?</summary>
Symbolic: individual notes can be changed.
</details>

## Key terms

* **Codec token:** a discrete code for a short slice of audio.
