"Jordan flew to Jordan for Amazon." A person, a country and a company. **Named entity recognition** finds such names in running text and says what each one is.

**You need:** [[Bidirectional and Stacked RNNs]] and [[Precision, Recall and F1]].

## Turning spans into labels

A name can be several words long: "New York Stock Exchange". So the task is to find **where a name starts, where it ends, and its type**. Networks prefer one label per word. The trick is a small code, called **BIO**:

* **B-** marks the first word of a name;
* **I-** marks a word inside the same name;
* **O** marks everything outside.

Why mark the beginning? Without it, two names side by side would melt into one.

```python
def spans(tags):
    """Turn BIO tags into (start, end, type)."""
    found, start = [], None
    for i, tag in enumerate(tags + ["O"]):
        if start is not None and not tag.startswith("I-"):
            found.append((start, i, tags[start][2:])); start = None
        if tag.startswith("B-"):
            start = i
    return found

words = "Ana gave Tim Cook New York bagels".split()
tags = ["B-PER", "O", "B-PER", "I-PER", "B-LOC", "I-LOC", "O"]
for start, end, kind in spans(tags):
    print(f"{kind}: {' '.join(words[start:end])}")
```

```output
PER: Ana
PER: Tim Cook
LOC: New York
```

## Words need their neighbours

A list of names will not do. "Jordan" is on the list of people and on the list of countries; "May", "Will" and "Apple" are ordinary words as well. And new names are invented every day.

The clues are around the name: "flew **to** …", "**Mr** …", "… **said**". They stand on both sides, so the model should read the whole sentence before deciding. This is why bidirectional networks suited the task, and why encoder models that look both ways do so well at it now.

Labels also depend on each other. "I-PER" cannot follow "O". Older systems added a layer that scores whole sequences of labels, a **conditional random field**, so that impossible ones are never chosen. It works like the Viterbi search in [[Hidden Markov Models]].

## Scoring: almost right is wrong

Suppose a model finds "York Stock Exchange" and misses "New". Most of its labels are right. Is the answer?

```python
truth = ["O", "O", "B-ORG", "I-ORG", "I-ORG", "I-ORG", "O", "O", "B-PER", "O", "O", "O"]
guess = ["O", "O", "O",     "B-ORG", "I-ORG", "I-ORG", "O", "O", "B-PER", "O", "O", "O"]
lazy = ["O"] * 12

def f1(truth, guess):
    t, g = set(spans(truth)), set(spans(guess))
    hit = len(t & g)
    return 2 * hit / (len(t) + len(g)) if t or g else 1.0

for name, tags in (("cuts off the first word", guess), ("finds nothing at all", lazy)):
    words_right = sum(a == b for a, b in zip(truth, tags)) / len(truth)
    print(f"{name:24} words right {words_right:.0%}   names right (F1) {f1(truth, tags):.0%}")
```

```output
cuts off the first word  words right 83%   names right (F1) 50%
finds nothing at all     words right 58%   names right (F1) 0%
```

Counting words, a model that finds **nothing** looks respectable, since most words are not names. So names are scored whole: start, end and type must all match. That is strict, and it is what a program using the result needs.

If it is too strict for you (in a search, "York Stock Exchange" may be good enough), count partial overlaps too, and say so.

## After finding, linking

Which Jordan? Knowing it is a country is a start. Connecting the name to one entry in a database is the next step, **entity linking**, and there the context has to choose between many people with the same name.

## Where it goes wrong

* **New fields.** A model trained on news knows politicians, not genes or engine parts. Expect a sharp drop, and label a few hundred sentences of your own.
* **Lower case and speech.** "apple pie" and "Apple" lose their difference when everything is lower case. Names written in scripts without capitals never had it.
* **Unfamiliar names.** Models do better on names common in their training data. Test with names from all the places your users come from, above all if the purpose is to **remove** personal data: a missed name is then a leak.
* **Disputed boundaries.** Is it "the University of Oxford" or "University of Oxford"? Decide in the guide for labellers ([[Labelling Data]]).

## Choosing

For standard types, use a ready-made pretrained model. For your own types, fine-tune a small encoder on labelled sentences. To start today without labels, ask a large language model to return the names as structured data, and then check that each returned name really **occurs in the text**, since it may tidy up or invent one.

The standard test set comes from a [2003 shared task](https://aclanthology.org/W03-0419/).

## Practise

<details><summary>Write BIO tags for "Maria Silva visited Rio de Janeiro".</summary>
B-PER I-PER O B-LOC I-LOC I-LOC.
</details>

<details><summary>A tool reports 97% word accuracy at finding names. What do you ask?</summary>
Its F1 on whole names, and what share of words are names. Labelling everything "O" might already score 90%.
</details>

## Key terms

* **Named entity:** a name of a person, place, organisation or similar.
* **BIO tagging:** marking each word as the beginning of, inside or outside a name.
