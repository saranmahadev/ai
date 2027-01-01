Training took all night. Save the result in the right form and it will load next year; in the wrong form, a renamed file will break it. And loading has one step that everybody forgets once.

**You need:** [[Your First Network in PyTorch]].

*The code here is not run by the site's checks; the outputs were produced with PyTorch 2 on a CPU.*

## Save the numbers, not the object

A model is two things: the **code** that describes its layers, and the **numbers** it has learned. Save the numbers:

```python no-run
import torch
from torch import nn

def make():
    return nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Dropout(0.5), nn.Linear(8, 1))

model = make()
# … train …
torch.save(model.state_dict(), "model.pt")

again = make()                                              # build the same shape from code
again.load_state_dict(torch.load("model.pt", weights_only=True))
```

`state_dict()` is a dictionary from layer names to arrays. It does not depend on where your files are or what your class is called.

You *can* save the whole object with `torch.save(model)`. Then the file remembers the **place of your code** at that moment. Move or rename a file, and it will not open.

## The step everybody forgets

Ask the same model the same question three times:

```python no-run
torch.manual_seed(0)
x = torch.randn(1, 4)
print("training mode:", [round(again(x).item(), 2) for _ in range(3)])
again.eval()
print("after eval(): ", [round(again(x).item(), 2) for _ in range(3)])
```

```text
training mode: [-0.1, 0.69, 0.69]
after eval():  [0.29, 0.29, 0.29]
```

A model starts in **training mode**. There, dropout switches off random units, so the answer changes from one time to the next. `eval()` turns that off. Batch normalisation also behaves differently in the two modes.

The nasty thing is that nothing fails. The model is merely worse than it was in your tests. If a loaded model disappoints, look for the missing `eval()` before anything else. (And call `train()` again if you go on training.)

## When the shapes do not match

```python no-run
other = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Dropout(0.5), nn.Linear(16, 1))
try:
    other.load_state_dict(torch.load("model.pt", weights_only=True))
except RuntimeError as error:
    print(str(error).split("\n")[1].strip())
```

```text
size mismatch for 0.weight: copying a param with shape torch.Size([8, 4]) from checkpoint, the shape in current model is torch.Size([16, 4]).
```

This is a helpful error: it names the layer and both shapes. The code no longer describes the model that was saved. So save the **settings** beside the weights, and build the model from them:

```python no-run
torch.save({"settings": {"width": 8}, "weights": model.state_dict(), "classes": ["cat", "dog"]}, "model.pt")
```

The list of classes belongs there as well. A model that says "class 1" is worth little when nobody remembers whether 1 was the dog.

You may be tempted by `strict=False`, which loads what fits and skips the rest. It is right when you swap the last layer on purpose ([[Transfer Learning and Fine-Tuning]]). Otherwise it silently leaves layers at their random starting values. Print what it returns: the lists of missing and unexpected names.

## A file can be a program

The older way of saving, *pickle*, can run **any code** when a file is opened. A model from a stranger could delete your files. `weights_only=True` allows numbers only. For sharing, the **safetensors** format holds nothing but arrays, and is what most public models use today.

## To finish training later

The weights alone are not enough to **continue** a run: the optimiser has its own memory ([[Checkpointing and Reproducibility]] shows what is lost without it). For *using* a model, the weights and settings are all you need.

A model trained on a graphics card can be opened without one: `torch.load("model.pt", map_location="cpu", weights_only=True)`.

## Check that it worked

Before you shut down the machine: load the file into a **new** program, run twenty known examples, and compare with the predictions you had. Two minutes, against the chance of losing the night.

## Practise

<details><summary>A loaded model gives different answers to the same input. What is missing?</summary>
model.eval(). Dropout is still active.
</details>

<details><summary>Why save the class names with the weights?</summary>
The model only outputs positions. Without the names, or if their order changes, every answer can be wrong while the model is perfect.
</details>

## Key terms

* **State dict:** a dictionary of a model's learned arrays by layer name.
* **Evaluation mode:** how a model behaves when it is used and not trained.
