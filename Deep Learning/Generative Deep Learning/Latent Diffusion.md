Running diffusion on millions of pixels is expensive. **Latent diffusion** compresses the image first, runs diffusion in that small space, and decodes at the end.

**You need:** [[Diffusion Sampling]], [[Variational Autoencoders]] and [[CNN Architectures: From LeNet to ResNet]].

![Text guides denoising in a small latent space, and a decoder turns the result into an image.](_figures/latent.svg)

## Three parts

1. A **VAE-style autoencoder**, trained once: image ↔ latent grid.
2. A **denoising network** that works on latents.
3. A **text encoder** whose outputs the denoiser attends to (**cross-attention**).

## The saving

A 512×512 colour image compressed by 8 in each direction with 4 channels:

```python
pixels = 512 * 512 * 3
latent = 64 * 64 * 4
print(f"{pixels:,} numbers → {latent:,}: {pixels / latent:.0f}× fewer")
```

```output
786,432 numbers → 16,384: 48× fewer
```

The autoencoder handles fine texture; diffusion spends its effort on content and layout (Rombach and others, [2021](https://arxiv.org/abs/2112.10752)). This is the design behind Stable Diffusion.

## The denoiser

Early systems used a **U-Net**, a CNN with skip connections. Many newer ones use a **diffusion Transformer** over latent patches ([Peebles and Xie, 2022](https://arxiv.org/abs/2212.09748)).

## Consequences

* The autoencoder limits fine detail: small text and faces can suffer however good the diffusion is.
* The same scheme serves video and audio with suitable compressors.

## Practise

<details><summary>Which part is run many times during generation?</summary>
The denoiser; the decoder runs once.
</details>

## Key terms

* **Latent space:** the compressed space the autoencoder defines.
