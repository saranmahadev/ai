Diffusion starts from noise and cleans it up. There is an older and quite different route: chop the picture into a grid of symbols from a fixed codebook, and then **predict the next symbol**, exactly as a language model predicts the next word. The same machinery, the same training, one model for words and pictures.

**You need:** [[Tokenizing Beyond Text]] and [[Decoder-Only Architectures]].

## Two steps

1. **Learn a codebook.** An encoder turns each patch of the picture into a vector, which is replaced by the nearest of, say, 8,192 learned entries ([[Competitive Learning and Vector Quantization]]). A decoder turns entries back into pixels. A 256×256 picture becomes a 16×16 grid: 256 symbols.
2. **Model the grid as a sequence.** Now it is next-token prediction over a vocabulary of 8,192.

The codebook sets the ceiling. Whatever the decoder cannot reproduce, no amount of clever sequence modelling will recover. Adding an adversarial loss to the codebook training is what made the reconstructions sharp enough to be worth modelling ([Esser and others, 2020](https://arxiv.org/abs/2012.09841)).

## The cost of going left to right

A 16×16 grid is 256 steps. That is fine. Quadruple the resolution and it is 4,096 steps, each one a full pass of the model.

```python
for side in (16, 32, 64):
    tokens = side * side
    print(f"{side}×{side} grid: {tokens:5} tokens   left to right: {tokens:5} passes"
          f"   in 12 parallel passes: {-(-tokens // 12):4} tokens committed per pass")
```

```output
16×16 grid:   256 tokens   left to right:   256 passes   in 12 parallel passes:   22 tokens committed per pass
32×32 grid:  1024 tokens   left to right:  1024 passes   in 12 parallel passes:   86 tokens committed per pass
64×64 grid:  4096 tokens   left to right:  4096 passes   in 12 parallel passes:  342 tokens committed per pass
```

So the interesting work has been in generating **many at once**. Predict all positions in parallel, keep the ones the model is most confident about, mask the rest, and repeat. A picture then takes eight or twelve passes instead of hundreds ([MaskGIT, 2022](https://arxiv.org/abs/2202.04200)). Another variant predicts the picture at a coarse scale first and refines it, so each step adds detail rather than a row ([Tian and others, 2024](https://arxiv.org/abs/2404.02905)).

## Why bother, when diffusion works?

| | Tokens | Diffusion |
| --- | --- | --- |
| Shares machinery with language models | entirely | no |
| Text and pictures in one sequence | natural | needs a bridge |
| Editing part of a picture | mask those tokens | inpainting |
| Fine texture and gradients | limited by the codebook | excellent |
| Mature tooling for images | less | much |

The first two rows are the reason this approach keeps coming back. If pictures are just tokens, a single model can read a sentence and write a picture in the same stream, with no separate image model bolted on ([[Unified Multimodal Generation]]). That is how several recent systems that generate text and images together are built.

## Where it shows its seams

* **Codebook collapse.** Training can leave most entries unused, so the effective vocabulary is a fraction of its nominal size. Watch how many entries are actually used.
* **Blocky artefacts** at patch boundaries, because the grid is a grid.
* **Order matters, and there is no natural one.** Reading a picture left to right and top to bottom is an arbitrary choice that the parallel methods above exist to avoid.
* **Quantisation is lossy by construction.** Photographic realism at high resolution still favours diffusion or a hybrid.

## Practise

<details><summary>A model reconstructs pictures from its codebook badly. Is a bigger sequence model worth training?</summary>
No. The decoder is the ceiling. Fix the codebook first; the sequence model can never produce something the decoder cannot draw.
</details>

<details><summary>Why can masked parallel generation produce a picture in 8 passes when left-to-right needs 256?</summary>
Each pass commits many tokens at once, wherever the model is already confident, instead of one per pass.
</details>

## Key terms

* **Image tokenizer:** an encoder, codebook and decoder that turn a picture into discrete symbols and back.
* **Codebook collapse:** most entries going unused during training.
* **Masked parallel decoding:** filling in many tokens per pass, confident ones first.
