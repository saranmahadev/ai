If images can be turned into **tokens**, a single next-token model can read and write text and pictures in one sequence.

**You need:** [[Multimodal Transformers as an Architecture Pattern]] and [[Byte Pair Encoding]].

![Text tokens and image codes share one vocabulary and one sequence.](_figures/unified.svg)

## The idea

A next-token model does not care what a token stands for. If image codes are given their own range of ids after the text ids, the same training objective covers both.

## One vocabulary

```python
text_vocab, image_codes = 50_000, 8_192
def image_token(code):
    return text_vocab + code

sequence = [101, 2002, 57, image_token(5), image_token(8000), 102]
print("vocabulary size:", f"{text_vocab + image_codes:,}")
print(["image" if t >= text_vocab else "text" for t in sequence])
```

```output
vocabulary size: 58,192
['text', 'text', 'text', 'image', 'image', 'text']
```

An image becomes hundreds or thousands of codes from a learned codebook ([[Tokenizing Beyond Text]]); a decoder turns generated codes back into pixels.

## Reading the sequence

The vocabulary of 58,192 holds text pieces and image codes side by side, and the sequence moves from text to image and back. The model learns when to switch from the order seen in training, usually marked by special begin and end tokens.

## Trade-offs

Simple and flexible: any mix and order. But the codebook loses fine detail, and token-by-token image generation is slow. The alternative is a language model that **hands off** to a diffusion model. [Chameleon (2024)](https://arxiv.org/abs/2405.09818) is an example of the single-model approach.

## Practise

<details><summary>What limits image quality in this design?</summary>
How well the codebook can reconstruct images, whatever the language model predicts.
</details>

## Key terms

* **Shared vocabulary:** one set of token ids covering several modalities.
