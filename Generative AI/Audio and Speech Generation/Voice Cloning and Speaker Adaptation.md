A multi-speaker model can imitate a new voice from a short recording, by describing the voice as a **vector**.

**You need:** [[Text-to-Speech Pipelines]].

## Separating what from who

The synthesiser takes two inputs: the text, which says what to pronounce, and the voice vector, which says how this person sounds. Because they are separate, any text can be spoken in a new voice.

## A voice as numbers

A **speaker encoder** maps any clip of a person to nearly the same vector. The synthesiser is conditioned on it. A crude stand-in, using pitch and resonance:

```python
import numpy as np
rate = 8000
t = np.arange(rate) / rate

def voice(pitch, resonance, seed):
    rng = np.random.default_rng(seed)
    harmonics = sum(np.sin(2 * np.pi * pitch * k * t + rng.random() * 6) / (1 + ((pitch * k - resonance) / 200) ** 2)
                    for k in range(1, 20))
    return harmonics + 0.05 * rng.normal(size=rate)

def embedding(x):
    spectrum = np.abs(np.fft.rfft(x))[:2000]
    v = spectrum.reshape(50, 40).sum(1)
    return v / np.linalg.norm(v)

alice, bob = embedding(voice(210, 900, 0)), embedding(voice(120, 500, 1))
new = embedding(voice(212, 910, 7))
print(f"new clip against Alice {new @ alice:.2f}, against Bob {new @ bob:.2f}")
```

```output
new clip against Alice 0.99, against Bob 0.38
```

Real encoders are trained on thousands of speakers to ignore what is said and keep who is saying it ([Jia and others, 2018](https://arxiv.org/abs/1806.04558)).

## Adaptation

With more audio, fine-tune part of the model on that voice ([[Parameter-Efficient Adaptation for Generation]]).

## Reading the similarity

The new clip scores 0.99 against Alice and 0.38 against Bob. The toy uses two measurements, and many real voices would share them; trained encoders are far better, and still make mistakes. Voice similarity alone should not authorise anything: recordings and clones can pass such checks.

## Consent and fraud

Cloned voices have been used in impersonation scams. Use a person's voice only with their permission, disclose synthetic speech, and do not treat a familiar voice on a call as proof of identity: confirm through another channel.

## Practise

<details><summary>Why can voice verification be attacked by cloning?</summary>
The clone is built to match the same characteristics the verifier checks.
</details>

## Key terms

* **Speaker embedding:** a vector describing a voice.
