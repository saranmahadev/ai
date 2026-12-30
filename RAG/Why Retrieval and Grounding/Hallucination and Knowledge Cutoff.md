A model has read nothing written after its training data ends, and nothing private. Asked anyway, it tends to produce a plausible answer.

**You need:** [[Parametric vs. Non-Parametric Knowledge]] and [[Hallucination and Factuality]].

## Two gaps

| Gap | Example |
| --- | --- |
| after the cut-off | last week's price change |
| never seen | your leave policy |
| seen rarely | details about an obscure topic |

## Why it does not just say "I don't know"

The network always produces a probability for every next token ([[What Is a Language Model]]). Fluency does not depend on knowing. Training and scoring that reward guesses over admitting uncertainty make this worse ([Kalai and others, 2025](https://arxiv.org/abs/2509.04664)):

```python
p_correct = 0.25                                   # a guess is right one time in four
for penalty in (0.0, 1.0):
    guess = p_correct * 1 - (1 - p_correct) * penalty
    print(f"penalty for a wrong answer {penalty}: guessing scores {guess:+.2f}, abstaining scores +0.00")
```

```output
penalty for a wrong answer 0.0: guessing scores +0.25, abstaining scores +0.00
penalty for a wrong answer 1.0: guessing scores -0.50, abstaining scores +0.00
```

With no penalty for being wrong, guessing always pays.

## What retrieval changes

The answer can come from a supplied passage, which a reader can open. It does not remove the problem: retrieval can return the wrong passage, and the model can ignore or misread the right one ([[Grounded Generation and Faithfulness]]).

## Practise

<details><summary>Does a later training cut-off fix private-data questions?</summary>
No. Your documents were never in any public training data.
</details>

## Key terms

* **Knowledge cutoff:** the date after which the training data contains nothing.
