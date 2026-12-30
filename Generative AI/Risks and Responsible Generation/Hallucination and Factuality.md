A generative model produces **plausible** text. When what is plausible is not true, we call it a **hallucination**.

**You need:** [[Human Evaluation of Generated Content]].

## Why it happens

* Training rewards predicting likely text, not true text.
* Rare facts are seen too few times to be learned well.
* Common evaluations score a guess above "I don't know", so models learn to guess ([Kalai and others, 2025](https://arxiv.org/abs/2509.04664)).

## The arithmetic of guessing

If a right answer scores 1 and a wrong one −t, answering with confidence c is worth c − (1 − c)·t. Saying nothing is worth 0. So answer only when c > t/(1 + t).

## Guessing and abstaining

```python
def expected_score(confidence, wrong_penalty):
    answer = confidence - wrong_penalty * (1 - confidence)
    return answer, 0.0                                   # abstaining scores zero

for penalty in (0, 1, 3):
    decisions = ["answer" if expected_score(c, penalty)[0] > 0 else "abstain" for c in (0.2, 0.6, 0.9)]
    print(f"penalty {penalty}: at confidence 0.2, 0.6, 0.9 →", decisions)
```

```output
penalty 0: at confidence 0.2, 0.6, 0.9 → ['answer', 'answer', 'answer']
penalty 1: at confidence 0.2, 0.6, 0.9 → ['abstain', 'answer', 'answer']
penalty 3: at confidence 0.2, 0.6, 0.9 → ['abstain', 'abstain', 'answer']
```

With no penalty for being wrong, answering always wins.

## Reading the table

With no penalty the threshold is 0, so even 20% confidence should answer. With a penalty of 1 the threshold is 0.5, and of 3 it is 0.75. A system graded like the first row learns to guess. The sums assume the confidence is accurate, and a model's stated confidence often is not, so check it against outcomes.

## Reducing it

* Give the model the source material ([[RAG]]) and ask it to quote.
* Verify claims, numbers, names and **citations**, which are often invented.
* Sample several times; disagreement is a warning sign, though agreement is no proof.
* Let the system say it does not know.

No current method removes hallucination.

## Practise

<details><summary>Why is a confident tone no evidence?</summary>
Fluency comes from the language model whether or not it has the fact.
</details>

## Key terms

* **Grounding:** tying output to a given source.
