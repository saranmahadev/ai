"When was the bridge opened?" The answer is in the article, in the third paragraph: six words in a thousand. A person skims, stops, and points. Teaching a network to **point** was one of the first tasks in which machines came to rival people on paper. It also showed how little such a score can mean.

**You need:** [[Encoder-Decoder Architectures with Attention]] and [[Named Entities]].

## Two fingers

You don't have to write an answer. You only have to say where it **starts** and where it **ends**. So the network reads question and text together, and gives each word two scores: one as the first word of the answer, and one as the last.

Then pick the pair with the highest sum. Two rules keep it sensible: the end can't come before the start, and answers aren't very long.

```python
import numpy as np
words = "The old bridge was closed in 1962 . The new one opened in May 1968 and cost two million .".split()
start = np.array([0, 0, 0, 0, 0, 1.0, 4.0, 0, 0, 0, 0, 0, 1.0, 3.8, 3.0, 0, 0, 0.5, 0, 0])
end   = np.array([0, 0, 0, 0, 0, 0, 2.5, 0, 0, 0, 0, 0, 0, 1.5, 4.5, 0, 0, 0, 1.0, 0])

print("best start:", words[start.argmax()], "  best end:", words[end.argmax()])
pairs = [(start[i] + end[j], i, j) for i in range(20) for j in range(i, min(i + 5, 20))]
for s, i, j in sorted(pairs, reverse=True)[:3]:
    print(f"{s:.1f}  {' '.join(words[i:j + 1])}")
```

```output
best start: 1962   best end: 1968
8.3  May 1968
7.5  1968
6.5  1962
```

Taken separately, the best start and the best end would give "1962 . The new one opened in May 1968". Judged as a **pair**, it's "May 1968".

The scores are made up. A real network learns them from tens of thousands of questions with marked answers, such as SQuAD ([2016](https://arxiv.org/abs/1606.05250)).

## "It doesn't say"

The network will always find a best pair, even if the text is about something else. So give it a place to point to for "no answer": a special word at the front. If that one scores higher than the best pair by some margin, it says nothing.

How large should the margin be? That's a choice of price. A wrong answer in a library is a nuisance, and in a hospital a danger ([[Thresholds, Costs and Trade-offs]]).

## How it is scored

* **Exact match:** the same words as the marked answer. "May 1968" against "in May 1968" gives zero.
* **Overlap (F1):** how many words are shared. Kinder, and it gives "May 1969" half marks for being wrong.

```python
def f1(a, b):
    a, b = a.lower().split(), b.lower().split()
    both = sum(min(a.count(w), b.count(w)) for w in set(a))
    return 0 if not both else round(2 * both / (len(a) + len(b)), 2)
for guess in ("May 1968", "in May 1968", "May 1969", "1962"):
    print(f"{guess:12} exact {int(guess == 'May 1968')}   overlap {f1(guess, 'May 1968')}")
```

```output
May 1968     exact 1   overlap 1.0
in May 1968  exact 0   overlap 0.8
May 1969     exact 0   overlap 0.5
1962         exact 0   overlap 0
```

## Better than people?

In 2018 networks passed the human score on SQuAD, and newspapers wrote that machines could now read. Then researchers changed the texts a little. They added one sentence that **sounded** like the answer, and wasn't. People weren't bothered, and the networks' scores fell apart.

They had learned a shortcut: find a sentence with the same words as the question, and take the thing in it that has the right form, a date for "when". That usually works, because the people who wrote the questions had the text in front of them, and borrowed its words.

It's worth remembering whenever you read "better than humans". On **this** set of questions, made in **this** way.

## Three kinds of question answering

| | Where is the answer? | Today |
| --- | --- | --- |
| **Point to it** | in the text you gave | exact, can be checked, can't invent |
| **Write it** | in the text, in your own words | joins several places, may add things |
| **Know it** | nowhere: from memory | may be wrong without any sign |

Chatbots mix all three, and don't tell you which. For contracts, medicine or the law, pointing has an advantage that hasn't aged: the answer is **there**, and you can see it. A good system does both. It writes an answer, and points to the place ([[RAG]]).

## Practise

<details><summary>Why may the end come at most a few words after the start?</summary>
Long spans get high sums by accident, and real answers of this kind are short. The limit also saves work.
</details>

<details><summary>A system answers 90% of questions correctly when an answer exists. What else do you need to know?</summary>
What it does when there is none. If it always answers, every such question gets a false one.
</details>

## Key terms

* **Extractive question answering:** marking the answer in a given text.
* **Span:** a stretch of text, given by its start and its end.
* **Exact match, F1:** the strict and the kind way of scoring an answer.
