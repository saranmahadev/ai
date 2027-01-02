Ask a model for the capital of France, and for the birthday of a little-known painter. Both answers come in the same calm tone. One is certain, the other made up. Does the model itself know the difference? Partly. But you have to ask in the right way.

**You need:** [[Probability Calibration]] and [[Hallucination and Factuality]].

## Three ways of asking

**1. Its probabilities.** How likely was each word? If the model wavers between "1871" and "1874", that shows. Base models are often quite well calibrated here ([Kadavath and others, 2022](https://arxiv.org/abs/2207.05221)). But the number measures the **wording**. "Paris", "It's Paris" and "The capital is Paris" share the probability among them, though they all say the same.

**2. Its words.** "How sure are you, in per cent?" Easy, and weak: models like to say 90 or 95, whatever the question.

**3. Ask again.** Put the same question ten times, with some randomness. If the answers agree in **meaning**, it probably knows. If you get seven different birthdays, it's guessing. This works from the outside, for any model.

```python
import numpy as np
rng = np.random.default_rng(0)
n = 2000
kind = rng.choice(["known", "myth", "gap"], n, p=[0.58, 0.07, 0.35])
def ask(k):                                                          # answer 0 is right, 1 is a popular mistake, the others are guesses
    if k != "gap" and rng.random() < 0.93: return 0 if k == "known" else 1
    return rng.integers(0, 12)
first = np.array([ask(k) for k in kind]); right = first == 0
agree = np.array([np.mean([ask(k) == a for _ in range(10)]) for k, a in zip(kind, first)])
says = np.clip(0.89 + 0.02 * (kind != "gap") + rng.normal(0, 0.05, n), 0.5, 1)    # what it says when asked how sure it is

print(f"right overall: {right.mean():.0%}")
print("it says it is:            " + "   ".join(f"{lo}-{lo + 10}%: right {right[(says >= lo / 100) & (says < lo / 100 + 0.1001)].mean():.0%}" for lo in (80, 90)))
print("ten more tries agree:     " + "   ".join(f"{name}: right {right[m].mean():.0%}" for name, m in (("rarely", agree < 0.4), ("mostly", agree >= 0.7))))
order = np.argsort(-agree, kind="stable"); half = order[:n // 2]
print(f"answer only the half with most agreement: right {right[half].mean():.0%}")
```

```output
right overall: 58%
it says it is:            80-90%: right 53%   90-100%: right 64%
ten more tries agree:     rarely: right 8%   mostly: right 91%
answer only the half with most agreement: right 91%
```

The model here is invented, and the pattern is the one that is found with real ones. The stated percentages tell right from wrong only a little. Agreement does it far better. But not perfectly: some of the answers it agrees on are wrong. Those are the **myths** that I built in, things the model has learned wrongly and repeats every time.

## The same meaning in other words

To count agreement, you have to know which answers are the same. "1871", "in the year 1871" and "around 1870"? Let a model sort them: does one follow from the other, and the other way round? Then see how the tries spread over the **groups**. One group: sure. Many: guessing. That's known as semantic entropy.

## Where agreement deceives

* **A common error.** If the internet is full of a myth, the model repeats it ten times out of ten. Agreement means "my training data was of one mind", and not "true".
* **No real differences.** With randomness set low, it always says the same.
* **Training for politeness.** Learning from people's ratings ([[Reinforcement Learning from Human Feedback (RLHF)]]) tends to spoil the probabilities. A sure tone is liked better.

## Teaching it to say "I don't know"

Ask the model questions with known answers, many times each. Where it's usually wrong, put "I don't know" into the training data. Where it's usually right, put the answer. It must be the **model's own** gaps. If you teach it to admit ignorance about things it knows, it learns to be coy. And if you teach it answers it doesn't have, it learns to make things up.

And change the scoring. Nearly all benchmarks give a point for a right answer and none for the rest. Under that rule, guessing always pays ([[Hallucination and Factuality]]).

## What to do with it

* **A second look.** Send the 20% with least agreement to a person, or to a search.
* **Show it where it matters,** in words: "I'm not certain about the date". "73%" looks exact, and nobody knows what to do with it.
* **Check it on your own questions.** Group them by stated or measured confidence, and count how many were right in each group.

## Practise

<details><summary>Asked ten times, the model gives the same wrong answer ten times. What kind of error is that?</summary>
A learned one. It's in the training data or follows from it. Only outside evidence helps here, such as a search.
</details>

<details><summary>Why does the probability of the exact sentence underrate how sure the model is?</summary>
It shares the probability among many ways of saying the same thing.
</details>

## Key terms

* **Verbalised confidence:** how sure a model says it is.
* **Self-consistency:** how often repeated answers agree.
* **Semantic entropy:** how widely the answers are spread over different meanings.
