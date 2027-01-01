A network trains on small groups of examples, in a new order each round. PyTorch splits that chore into two parts: a **Dataset** knows how to fetch **one** example, and a **DataLoader** turns it into shuffled batches.

**You need:** [[Your First Network in PyTorch]] and [[Stochastic Gradient Descent]].

*The code here is not run by the site's checks; the outputs were produced with PyTorch 2 on a CPU.*

## One example at a time

A million photographs do not fit in memory. So do not load them. Say how many there are and how to get number *i*:

```python no-run
import torch
from torch.utils.data import Dataset, DataLoader

class Sentences(Dataset):
    def __init__(self, sentences):
        self.sentences = sentences                 # usually: a list of file names

    def __len__(self):
        return len(self.sentences)

    def __getitem__(self, i):                      # usually: open file i, prepare it
        return torch.tensor(self.sentences[i])
```

Nothing is read until somebody asks for it. That is the whole idea, and it works for files, databases and things made on the fly.

## Then batches

```python no-run
torch.manual_seed(0)
loader = DataLoader(range(6), batch_size=2, shuffle=True)
for epoch in (1, 2):
    print(epoch, [batch.tolist() for batch in loader])
print([batch.tolist() for batch in DataLoader(range(7), batch_size=3)])
print([batch.tolist() for batch in DataLoader(range(7), batch_size=3, drop_last=True)])
```

```text
1 [[0, 4], [3, 5], [2, 1]]
2 [[2, 3], [1, 5], [4, 0]]
[[0, 1, 2], [3, 4, 5], [6]]
[[0, 1, 2], [3, 4, 5]]
```

With `shuffle=True` each round has a new order. Use it for training and not for testing. If examples come sorted, all cats and then all dogs, a network trained without shuffling swings back and forth.

Seven examples in threes leave one over. A batch of one gives a noisy step, and breaks layers that need to compare examples, such as batch normalisation. `drop_last=True` leaves it out **in training**. In testing keep it, or you will not test everything.

## When examples have different lengths

Sentences do. Batches must be rectangular. So the first try fails:

```python no-run
data = Sentences([[1, 2, 3], [4, 5], [6], [7, 8, 9, 10], [11, 12], [13]])
try:
    next(iter(DataLoader(data, batch_size=4)))
except RuntimeError as error:
    print(error)
```

```text
stack expects each tensor to be equal size, but got [3] at entry 0 and [2] at entry 1
```

Say yourself how a list of examples becomes a batch, with a `collate_fn`. Fill the short ones up, and **pass the lengths along**:

```python no-run
from torch.nn.utils.rnn import pad_sequence

def pad(examples):
    lengths = torch.tensor([len(e) for e in examples])
    return pad_sequence(examples, batch_first=True), lengths

for x, lengths in DataLoader(data, batch_size=4, collate_fn=pad):
    print(x.tolist(), lengths.tolist())
```

```text
[[1, 2, 3, 0], [4, 5, 0, 0], [6, 0, 0, 0], [7, 8, 9, 10]] [3, 2, 1, 4]
[[11, 12], [13, 0]] [2, 1]
```

The zeros are filling, not words. Without the lengths the model cannot know that, and will learn from them. Each batch is only as wide as its own longest sentence, so putting sentences of similar length together saves a good deal of work.

## When the machine is waiting for data

A graphics card that sits idle while pictures are being opened is money lost. `num_workers=4` starts four helper programs that prepare batches ahead of time. Measure: go once through the loader **without training**. If that takes nearly as long as training does, loading is your bottleneck, and a faster card will change nothing ([[Profiling a Training Step]]).

Start with `num_workers=0` while you are finding mistakes. Errors inside helpers are harder to read.

## Where it goes wrong

* **Test data prepared like training data.** Random flips and crops belong to training only. Make two datasets.
* **The same "random" change each time.** If `__getitem__` creates its own generator with a fixed seed, every picture is flipped in the same way in every round.
* **Slow work in the wrong place.** Anything that comes out the same each time should be done once, beforehand, and saved.

Before you train, look at one batch with your own eyes: shapes, smallest and largest value, and two or three pictures with their labels. It takes a minute, and finds more bugs than any other minute you will spend.

## Practise

<details><summary>Why should __getitem__ open the file, and not __init__?</summary>
So that only the pictures in use are in memory, and the helpers can open files at the same time.
</details>

<details><summary>Accuracy on the test set changes a little each time you run the test. What do you check?</summary>
Whether the test data goes through random changes, or the model was left in training mode.
</details>

## Key terms

* **Dataset:** an object that gives the number of examples and fetches one by its number.
* **Collate function:** how separate examples are joined into a batch.
* **Padding:** filling short examples so that all in a batch have the same size.
