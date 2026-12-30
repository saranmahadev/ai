Training is: take stretches of text, predict every next token at once, and adjust. The details of data, loss and schedule decide whether it works.

**You need:** [[Assembling One Transformer Block]] and [[Learning Rate Schedules and Warmup]].

## One window, many lessons

A window of 64 tokens is not one example but 64: predict token 2 from token 1, token 3 from the first two, and so on. The causal mask lets all of them be computed in one pass without any seeing its answer.

## The ingredients

* **Data:** random windows of length T from a long stream of tokens. The target is the same window shifted by one, so one window gives T training examples.
* **Loss:** cross-entropy at every position, averaged.
* **Optimiser:** AdamW, with gradient clipping.
* **Schedule:** a short warm-up, then decay.

```python
import numpy as np
tokens = np.arange(100, 120)
T, start = 5, 3
x, y = tokens[start:start + T], tokens[start + 1:start + T + 1]
for i in range(T):
    print(f"given {x[:i + 1].tolist()} predict {y[i]}")
```

```output
given [103] predict 104
given [103, 104] predict 105
given [103, 104, 105] predict 106
given [103, 104, 105, 106] predict 107
given [103, 104, 105, 106, 107] predict 108
```

## What residuals and norm placement do

The same small language model, varying depth, residual connections, norm placement and learning rate:

```python no-run
import random, math
import torch
from torch import nn
import torch.nn.functional as F
torch.manual_seed(0); random.seed(0)
NOUNS=["dog","cat","bird","fox","cow","pig"]
def sentence():
    one,two=random.choice(NOUNS),random.choice(NOUNS); p,o=random.random()<0.5,random.random()<0.5
    return f"the {one+('s' if p else '')} near the {two+('s' if o else '')} {'are' if p else 'is'} {random.choice(['tired','happy','small'])}. "
text="".join(sentence() for _ in range(5000))
chars=sorted(set(text)); data=torch.tensor([chars.index(c) for c in text]); T,width=64,64
class Block(nn.Module):
    def __init__(s,residual=True,pre=True):
        super().__init__(); s.residual,s.pre=residual,pre
        s.n1,s.n2=nn.LayerNorm(width),nn.LayerNorm(width)
        s.attn=nn.MultiheadAttention(width,4,batch_first=True)
        s.ff=nn.Sequential(nn.Linear(width,4*width),nn.GELU(),nn.Linear(4*width,width))
    def sub(s,x,f,norm):
        if not s.residual: return f(norm(x))
        return x+f(norm(x)) if s.pre else norm(x+f(x))
    def forward(s,x):
        n=x.shape[1]; mask=torch.ones(n,n,dtype=bool).triu(1)
        x=s.sub(x,lambda h:s.attn(h,h,h,attn_mask=mask,need_weights=False)[0],s.n1)
        return s.sub(x,s.ff,s.n2)
def run(layers,residual=True,pre=True,warmup=100,lr=3e-3,steps=400,seed=0):
    torch.manual_seed(seed)
    tok,pos=nn.Embedding(len(chars),width),nn.Embedding(T,width)
    blocks=nn.ModuleList(Block(residual,pre) for _ in range(layers))
    norm,head=nn.LayerNorm(width),nn.Linear(width,len(chars))
    params=[p for m in (tok,pos,blocks,norm,head) for p in m.parameters()]
    opt=torch.optim.AdamW(params,lr=lr)
    g=torch.Generator().manual_seed(seed); log={}
    for step in range(1,steps+1):
        for q in opt.param_groups: q["lr"]=lr*min(1,step/max(1,warmup))
        i=torch.randint(0,len(data)-T-1,(16,),generator=g)
        x=torch.stack([data[j:j+T] for j in i]); y=torch.stack([data[j+1:j+T+1] for j in i])
        h=tok(x)+pos(torch.arange(T))
        for b in blocks: h=b(h)
        loss=F.cross_entropy(head(norm(h)).flatten(0,1),y.flatten())
        opt.zero_grad(); loss.backward()
        opt.step()
        if step in (100,steps): log[step]=round(loss.item(),3)
    return log

print("loss after 100 and 400 steps")
for name, kw in (("pre-norm", {}), ("post-norm", {"pre": False}), ("no residuals", {"residual": False})):
    for layers in (2, 12):
        print(f"{name:13} {layers:2} layers:", run(layers, **kw))
for pre in (True, False):
    print(f"rate 1e-2, no warm-up, 6 layers, {'pre' if pre else 'post'}-norm:", run(6, pre=pre, lr=1e-2, warmup=1))
```

```text
loss after 100 and 400 steps
pre-norm       2 layers: {100: 0.919, 400: 0.222}
pre-norm      12 layers: {100: 0.735, 400: 0.221}
post-norm      2 layers: {100: 0.872, 400: 0.229}
post-norm     12 layers: {100: 0.777, 400: 0.345}
no residuals   2 layers: {100: 1.376, 400: 0.257}
no residuals  12 layers: {100: 2.7, 400: 2.684}
rate 1e-2, no warm-up, 6 layers, pre-norm: {100: 0.319, 400: 0.224}
rate 1e-2, no warm-up, 6 layers, post-norm: {100: 1.613, 400: 1.144}
```

Read it as follows. The lowest loss reachable here is well above zero, because the nouns are chosen at random.

* Without residual connections, depth 12 **does not learn**.
* At a normal rate, both norm placements train; post-norm ends a little worse at depth 12.
* At a high rate, **pre-norm** still trains and post-norm does badly.

One seed on a toy task: the direction is well established, the exact numbers are not.

## Practise

<details><summary>Why is one window of length T worth T examples?</summary>
Every position predicts its next token, using only what precedes it.
</details>

## Key terms

* **Warm-up:** raising the learning rate gradually at the start.
