A model has read nothing written after its training data ends, and nothing private. Asked anyway, it tends to produce a plausible answer.

**You need:** [[Parametric vs. Non-Parametric Knowledge]] and [[Hallucination and Factuality]].

## Two gaps

| Gap | Example |
| --- | --- |
| after the cut-off | last week's price change |
| never seen | your leave policy |
| seen rarely | details about an obscure topic |

## Why obscure facts are the riskiest

A fact repeated thousands of times in training is learned well. A fact seen once or twice leaves little trace, yet the question about it looks just like any other, so the model completes it with something **typical**: a likely-sounding year, name or number. That is why errors cluster around details, references, figures and quotations, and why a confident, specific answer is no sign of a correct one.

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

## Reading the scores

A guess that is right one time in four is worth +0.25 when wrong answers cost nothing, so a system trained or ranked that way should always guess. Charge one point for a wrong answer and the same guess is worth −0.50: now saying "I don't know" is the better move. In general it pays to answer only when the chance of being right exceeds penalty ÷ (1 + penalty). Your own application sets that penalty, high for a dosage and low for a film suggestion.

## What retrieval changes

The answer can come from a supplied passage, which a reader can open. It does not remove the problem: retrieval can return the wrong passage, and the model can ignore or misread the right one ([[Grounded Generation and Faithfulness]]).

## Practise

<details><summary>Does a later training cut-off fix private-data questions?</summary>
No. Your documents were never in any public training data.
</details>

## Key terms

* **Knowledge cutoff:** the date after which the training data contains nothing.
