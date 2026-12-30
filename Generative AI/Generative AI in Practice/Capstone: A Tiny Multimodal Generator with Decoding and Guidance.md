Text condition in, image out: a model that draws the digit you ask for, trained from scratch, steered with guidance and **evaluated**.

**You need:** [[Classifier-Free Guidance]], [[Text-to-Image Pipelines]] and [[Diversity and Mode Collapse in Generation]].

## The pieces

| Piece | In this program |
| --- | --- |
| condition | a digit label, with a "none" label |
| training | [[Flow Matching]]: predict the direction from data to noise |
| guidance | classifier-free, from dropping the label 10% of the time |
| sampling | 50 small steps from noise |
| evaluation | a separately trained classifier, and variety across samples |

## Predict first

What will the classifier say about digits generated with guidance 0? With 1? What happens to variety as guidance grows?

## The program

```python no-run
import numpy as np
import torch
from torch import nn
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression

torch.manual_seed(0)
digits = load_digits()
X = torch.tensor(digits.data / 8 - 1, dtype=torch.float32)           # pixels in [-1, 1]
y = torch.tensor(digits.target)
NONE = 10                                                             # the "no condition" label

class Denoiser(nn.Module):
    """Predicts the noise in an image, given the noise level and (maybe) the digit."""
    def __init__(self):
        super().__init__()
        self.label = nn.Embedding(11, 64)
        self.time = nn.Sequential(nn.Linear(1, 64), nn.SiLU(), nn.Linear(64, 64))
        self.net = nn.Sequential(nn.Linear(64 + 128, 256), nn.SiLU(), nn.Linear(256, 256), nn.SiLU(), nn.Linear(256, 64))

    def forward(self, x, t, c):
        return self.net(torch.cat([x, self.time(t), self.label(c)], 1))

def mix(x0, noise, t):                                                # straight path from data to noise
    return (1 - t) * x0 + t * noise

model = Denoiser()
opt = torch.optim.AdamW(model.parameters(), lr=2e-3)
for step in range(1, 6001):
    i = torch.randint(0, len(X), (128,))
    noise, t = torch.randn(128, 64), torch.rand(128, 1)
    c = y[i].clone()
    c[torch.rand(128) < 0.1] = NONE                                   # drop the condition sometimes
    loss = ((model(mix(X[i], noise, t), t, c) - (noise - X[i])) ** 2).mean()   # flow matching
    opt.zero_grad(); loss.backward(); opt.step()
    if step in (1, 1000, 6000):
        print(f"step {step:4}  loss {loss.item():.3f}")

@torch.no_grad()
def generate(digit, guidance, n=200, steps=50, seed=1):
    g = torch.Generator().manual_seed(seed)
    x = torch.randn(n, 64, generator=g)
    c, none = torch.full((n,), digit), torch.full((n,), NONE)
    for k in range(steps, 0, -1):
        t = torch.full((n, 1), k / steps)
        v_free, v_cond = model(x, t, none), model(x, t, c)
        v = v_free + guidance * (v_cond - v_free)                     # classifier-free guidance
        x = x - v / steps
    return x.clamp(-1, 1)

judge = LogisticRegression(max_iter=5000).fit(X.numpy(), y.numpy())
print("guidance  judged correct  variety")
for guidance in (0.0, 1.0, 2.0, 5.0):
    correct, variety = [], []
    for digit in range(10):
        out = generate(digit, guidance, n=100, seed=digit).numpy()
        correct.append((judge.predict(out) == digit).mean())
        variety.append(out.std(0).mean())
    print(f"{guidance:8}  {np.mean(correct):14.0%}  {np.mean(variety):.3f}")

art = lambda img: "\n".join("".join(" .:#"[min(3, int((v + 1) * 2))] for v in row) for row in img.reshape(8, 8))
print("a generated 3:")
print(art(generate(3, 2.0, n=1)[0].numpy()))
```

```text
step    1  loss 1.749
step 1000  loss 0.561
step 6000  loss 0.484
guidance  judged correct  variety
     0.0              9%  0.374
     1.0             97%  0.290
     2.0            100%  0.274
     5.0            100%  0.311
a generated 3:
  :##:  
 .:.:#  
    ##  
    #.  
    ##  
    .:: 
   .##. 
  ###.  
```

## Reading the result

* With **no guidance** the label is ignored, and the digit asked for appears about one time in ten.
* With guidance it appears almost always.
* Variety is reported separately, because a model drawing one perfect 3 every time would pass the first test.

The judge is a simple classifier, so "correct" means "looks correct to it".

## What is missing from a real system

The condition here is one of ten labels. A text-to-image model replaces it with a sentence, encoded into vectors and read by cross-attention, and works in a latent space at far higher resolution. The training target, the dropped condition and the guidance step are the same ideas. The "variety" column does not fall steadily here, which is a reminder that small runs give noisy numbers: repeat with other seeds before reading a trend.

## Extend it

1. Condition on two properties, such as digit and thickness.
2. Measure a Fréchet distance between generated and real digits.
3. Fine-tune with a small adapter on a new "style" of digits.

## Practise

<details><summary>Why evaluate with a model that did not generate the images?</summary>
A system judging itself cannot reveal its own blind spots.
</details>

## Key terms

* **Conditional generation:** producing samples that match a given input.
