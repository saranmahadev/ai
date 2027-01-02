Somebody has spent a million on training a network, and gives it away. Loading it takes three lines. Using it **properly** takes a little more care, and most of the trouble comes from one place: you feed it something other than what it was trained on.

**You need:** [[Transfer Learning and Fine-Tuning]] and [[Saving and Loading Models]].

## Three lines

On hubs such as Hugging Face, you'll find hundreds of thousands of models, each under a name:

```python no-run
from transformers import pipeline
classify = pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")
classify("The battery died after a week.")
```

This downloads the weights once, and keeps them. Behind the scenes, `pipeline` does three things: it **prepares** the input, runs the network, and **translates** the output. If you load only the network, the first and the third are up to you.

## Prepare the input exactly as in training

A network has never seen "a picture". It has seen numbers in a certain range and order, at a certain size. Give it others, and it won't complain. It will just be wrong.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
X, y = load_digits(return_X_y=True); X = X / 16                   # trained on 0 to 1, white ink on black
net = MLPClassifier((64,), max_iter=400, random_state=0).fit(X[:1200], y[:1200])
Xt, yt = X[1200:], y[1200:]
for name, Z in (("as in training", Xt), ("range 0 to 255", Xt * 255), ("black ink on white", 1 - Xt),
                ("rows and columns swapped", Xt.reshape(-1, 8, 8).transpose(0, 2, 1).reshape(-1, 64))):
    print(f"{name:26} right {net.score(Z, yt):.0%}")
```

```output
as in training             right 93%
range 0 to 255             right 92%
black ink on white         right 0%
rows and columns swapped   right 10%
```

No error, no warning. Only the third and fourth rows would make you suspicious. The second is the nasty one. This small network happens to shrug it off, so the mistake goes unnoticed. In the next, larger one it may cost ten points, and you'd say "the model isn't that good".

So always load the preparation **together** with the weights: `AutoImageProcessor`, `AutoTokenizer` or the `transforms` that belong to the weights in torchvision. Never write them yourself from memory.

For text the same holds for the tokenizer. Every model has its own, and the wrong one turns your sentence into gibberish. Some models also want a certain phrase before the input, such as "query:". You'll find that in the model card.

## Read the card first

Each model comes with a description, the **model card**. Look for:

| Question | Why |
| --- | --- |
| What was it trained on? | Reviews of films aren't emails to a bank |
| Which languages? | "multilingual" can mean a little of each |
| What may I do with it? | Some licences forbid business use |
| How was it tested? | Only on its own kind of data? |
| How large is it? | Number of weights × 2 bytes, roughly, in memory |

Downloads and likes are a hint, and not a test. Take three candidates, and run them on 50 examples of **your own**. That takes an hour, and beats any ranking.

## Safe and repeatable

* **The format.** Old files can contain code that runs when you load them. Prefer files ending in `.safetensors`, which hold numbers and nothing else.
* **`trust_remote_code=True`** means just what it says: you run a stranger's program. Read it first.
* **Pin the version.** The name points to the newest upload, and it can change overnight. Add `revision="<commit>"`.
* **Keep a copy.** Models disappear from hubs.

## Use as it is, or adapt?

1. Try it as it is.
2. Use its **vectors**, and train a small classifier on top. With a few hundred labels, this is often all you need.
3. Only then fine-tune the whole network.

Each step costs about ten times as much as the one before.

## Practise

<details><summary>A model scores 91% in its card and 62% on your pictures. What do you check first?</summary>
The preparation: size, range, colour order. After that, whether your pictures look like those it was trained on.
</details>

<details><summary>Why is a model's output "LABEL_1" of no use until you have read the card?</summary>
Nothing in the numbers says what class 1 is. In some models it's "positive", in others the reverse.
</details>

## Key terms

* **Model hub:** a place to share and download trained models.
* **Model card:** the description of what a model is, how it was made and what it may be used for.
* **Preprocessing:** turning raw input into exactly the form the network was trained on.
