A **language model** assigns a probability to the next token given the ones before it. A **large** language model is that idea, with a Transformer, billions of parameters and much of the written web.

**You need:** [[Language Models from N-grams to Networks]] and [[Decoder-Only Architectures]].

![Text goes in; a probability for every possible next token comes out; one is chosen and appended.](_figures/lm.svg)

## The smallest one

Count which word follows which:

```python
import random
from collections import Counter, defaultdict
text = ("the cat sat on the mat . the dog sat on the rug . the cat saw the dog . "
        "a dog ran to the mat . a cat ran to the rug . ").split()
follows = defaultdict(Counter)
for a, b in zip(text, text[1:]):
    follows[a][b] += 1

total = sum(follows["the"].values())
print("after 'the':", {w: round(n / total, 2) for w, n in follows["the"].most_common()})

random.seed(4)
words = ["the"]
while words[-1] != "." and len(words) < 12:
    options = follows[words[-1]]
    words.append(random.choices(list(options), weights=options.values())[0])
print(" ".join(words))
```

```output
after 'the': {'cat': 0.25, 'mat': 0.25, 'dog': 0.25, 'rug': 0.25}
the cat sat on the cat saw the rug .
```

It writes new sentences by predicting one word at a time. An LLM does the same, using **all** the preceding context instead of one word.

## Reading the tiny model

After "the", four words are equally likely, because each followed it once. Having seen only the previous word, the model cannot know whether "the" came after "sat on", so it can produce "the cat saw the rug" and could as easily wander in circles. Longer context is what separates this from an LLM: with all the preceding words in view, the probabilities depend on who did what, the topic and the style.

The model holds **probabilities**, not a list of facts or sentences. Generation is repeated sampling: pick a token, append it, ask again.

## From predicting to being useful

| Stage | Result |
| --- | --- |
| pretraining | a **base model** that continues documents |
| instruction tuning | follows requests ([[Supervised Fine-Tuning (SFT)]]) |
| preference training | answers the way people prefer ([[Reinforcement Learning from Human Feedback (RLHF)]]) |
| deployment | prompts, tools, retrieval and safeguards around it |

A chat assistant is all four, not just the network.

## Why prediction teaches so much

To predict the next word of a proof, a recipe or a program well, it helps to have captured grammar, facts and some of the reasoning behind them. How deep that capture goes is an open question, and fluency is not evidence that a statement is true.

## Practise

<details><summary>What does a base model do if you ask it a question?</summary>
It continues the text, which may mean answering, or adding more questions.
</details>

## Key terms

* **Base model:** a model after pretraining only.
