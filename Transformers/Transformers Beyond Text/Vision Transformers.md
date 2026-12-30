Cut an image into patches, treat each as a token, and use an ordinary Transformer encoder.

**You need:** [[Tokenizing Beyond Text]], [[Learned Positional Embeddings]] and [[Assembling One Transformer Block]].

![Patches become vectors, position vectors are added, an encoder processes them, and one output predicts the class.](_figures/vit.svg)

## What the encoder is not told

To the Transformer the patches are just a set of vectors. Which patch is above or beside which must come from the position vectors, and be learned.

## Patch to prediction, trained

On 8×8 digit images with 2×2 patches, so 16 tokens. It also checks what the position vectors contribute:

```python no-run
import numpy as np
import torch
from torch import nn
from sklearn.datasets import load_digits

digits = load_digits()
X, y = torch.tensor(digits.data / 16, dtype=torch.float32).reshape(-1, 8, 8), torch.tensor(digits.target)
order = torch.tensor(np.random.default_rng(0).permutation(1797))
train, test = order[:1200], order[1200:]
patches = X.unfold(1, 2, 2).unfold(2, 2, 2).reshape(-1, 16, 4)       # (images, 16 patches, 4 pixels)

def run(positions=True):
    torch.manual_seed(0)
    embed, pos = nn.Linear(4, 64), nn.Parameter(torch.zeros(16, 64))
    nn.init.normal_(pos, std=0.02)
    layer = nn.TransformerEncoderLayer(64, 4, 128, dropout=0.1, batch_first=True, norm_first=True)
    encoder, head = nn.TransformerEncoder(layer, 3, enable_nested_tensor=False), nn.Linear(64, 10)
    params = [*embed.parameters(), *encoder.parameters(), *head.parameters(), pos]
    opt = torch.optim.AdamW(params, lr=3e-3, weight_decay=0.05)
    for epoch in range(40):
        encoder.train()
        for batch in train[torch.randperm(1200)].split(64):
            h = encoder(embed(patches[batch]) + (pos if positions else 0))
            loss = nn.functional.cross_entropy(head(h.mean(1)), y[batch])
            opt.zero_grad(); loss.backward(); opt.step()
    encoder.eval()
    with torch.no_grad():
        h = encoder(embed(patches[test]) + (pos if positions else 0))
        return (head(h.mean(1)).argmax(1) == y[test]).float().mean().item()

print(f"with position vectors:    {run():.3f}")
print(f"without position vectors: {run(False):.3f}")
```

```text
with position vectors:    0.955
without position vectors: 0.682
```

Without positions the model sees a **bag of patches** and cannot tell where each stroke was.

## Reading the two accuracies

With positions, 95.5%; without, 68.2%. That the bag of patches still gets two thirds right shows how much the **content** of patches says about a digit: a loop or a long bar. The remaining errors are those where arrangement decides, such as telling a 6 from a 9.

## Compared with CNNs

A [[The Convolution Operation|convolutional network]] builds in locality and translation; a ViT must learn them, so it needs more data or strong augmentation. With large-scale pretraining ViTs match or pass CNNs ([Dosovitskiy and others, 2020](https://arxiv.org/abs/2010.11929)).

## Practise

<details><summary>Why is attention cost a concern for large images?</summary>
The number of patches grows with the area, and attention with its square. Windowed designs such as Swin address this.
</details>

## Key terms

* **Patch embedding:** a linear layer from a patch's pixels to a token vector.
