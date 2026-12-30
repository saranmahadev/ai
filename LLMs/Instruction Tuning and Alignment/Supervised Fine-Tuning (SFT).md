**SFT** shows a base model examples of requests with good responses and trains it to produce the responses.

**You need:** [[Causal Language Modeling as a Pretraining Objective]] and [[Compute-Optimal Scaling (Chinchilla)]].

## Same loss, chosen text

It is next-token prediction, but counted **only on the response**:

```python
import numpy as np
tokens  = ["<user>", "What", "is", "2+2", "?", "<assistant>", "4", "<end>"]
logprob = [-3.0,     -2.5,   -0.4, -4.0,  -0.2, -0.1,          -1.6, -0.9]     # illustrative
counted = [False,    False,  False, False, False, False,        True,  True]

loss = -np.mean([lp for lp, c in zip(logprob, counted) if c])
for t, c in zip(tokens, counted):
    print(f"{t:12} {'counts' if c else '-'}")
print(f"loss {loss:.2f}")
```

```output
<user>       -
What         -
is           -
2+2          -
?            -
<assistant>  -
4            counts
<end>        counts
loss 1.25
```

The prompt is given, not learned. The model learns what to say after it, including when to **stop** (the end token).

## Reading the mask

The tokens of the question are marked "-": the model sees them but is not graded on predicting them. Only the answer and the end token count. Without the end token in the loss, a model may answer and then carry on writing, inventing the user's next message.

## What it changes

Mostly format and behaviour: following instructions, a helpful register, refusing some things. The knowledge largely comes from pretraining, as the [[A Fine-Tuning Walkthrough|walkthrough]] shows.

## Where it goes quietly wrong

* **A different template at use.** If training wrapped turns in one set of markers and the application sends another, the model sees unfamiliar text and behaves more like the base model. No error is raised.
* **Truncation.** A long example cut to fit may lose the response, leaving nothing to grade, or lose the end token, teaching the model to run on.
* **Uniform examples.** If every good answer is long and begins the same way, the model learns that as part of being helpful.

Before training, print a few examples exactly as the model will receive them, with the mask beside each token.

## Limits

* The model imitates the examples, including their mistakes and length.
* Teaching it to state facts it does not have can teach it to **invent** them ([Gekhman and others, 2024](https://arxiv.org/abs/2405.05904)).

## Practise

<details><summary>Why is the loss not computed on the user's words?</summary>
The aim is to produce responses, not to imitate users.
</details>

## Key terms

* **Base model / tuned model:** before and after this kind of training.
