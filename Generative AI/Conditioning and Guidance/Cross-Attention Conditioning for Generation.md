How does a sentence reach the pixels? In many generators, image positions **attend** to the words of the prompt.

**You need:** [[Encoder-Decoder Architectures as a Pattern]].

## Why attention fits

A prompt is a sequence of any length, and different parts of a picture need different words. Attention lets every position pull the information it needs from however many words there are.

## Queries from the image, keys and values from the text

```python
import numpy as np
words = ["a", "red", "ball"]
# Toy feature vectors: (redness, roundness, function word)
text = np.array([[0.0, 0.0, 1.0], [3.0, 0.0, 0.0], [0.0, 3.0, 0.0]])
positions = {"centre of the ball": [1.0, 1.0, 0.0], "rim of the ball": [0.2, 1.0, 0.0], "background": [0.0, 0.0, 0.8]}

for name, q in positions.items():
    s = text @ np.array(q)
    a = np.exp(s) / np.exp(s).sum()
    print(f"{name:19}", "  ".join(f"{w} {v:.2f}" for w, v in zip(words, a)))
```

```output
centre of the ball  a 0.02  red 0.49  ball 0.49
rim of the ball     a 0.04  red 0.08  ball 0.88
background          a 0.53  red 0.24  ball 0.24
```

Each position takes information mostly from the words relevant to it. In a real model the queries, keys and values are learned, and this repeats in many layers at every denoising step.

## Reading the three rows

The centre of the ball draws equally on "red" and "ball", the rim mostly on "ball", the background mostly on "a". The weights in each row sum to 1, so a position must attend to **something**, even if no word is about it, which is why filler words often soak up the background.

## Attention maps as a handle

The map for one word shows where it is being drawn. Editing those maps changes one part of a picture and keeps the layout ([Prompt-to-Prompt, 2022](https://arxiv.org/abs/2208.01626)). Latent diffusion introduced this conditioning at scale ([Rombach and others, 2021](https://arxiv.org/abs/2112.10752)); newer designs instead put text and image tokens in one joint attention.

## Where prompts go wrong

Attributes can leak between objects ("a red cube and a blue ball"), and counting is unreliable: attention gives no strict binding of word to object.

## Practise

<details><summary>Why is the attention table not square?</summary>
There is one row per image position and one column per word.
</details>

## Key terms

* **Binding:** attaching each property to the right object.
