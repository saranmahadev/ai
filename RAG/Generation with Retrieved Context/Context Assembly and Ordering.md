Retrieval returns a list of passages. How you turn them into a prompt affects the answer.

**You need:** [[Anatomy of a RAG Pipeline]] and [[Context Rot and Lost-in-the-Middle Effects]].

![Instructions first, then labelled passages with the strongest at the edges, then the question last.](_figures/prompt.svg)

## Why assembly matters

The model sees only the final string. Good retrieval can still be wasted if passages run together, lack their source, contradict the instructions or bury the key sentence in the middle of thousands of words.

## A prompt builder

```python
hits = [("handbook#leave", "24 days of paid leave a year.", 0.91),
        ("handbook#carry", "Up to 5 unused days carry over to March.", 0.84),
        ("handbook#leave-copy", "24 days of paid leave a year.", 0.83),
        ("handbook#parental", "26 weeks of paid parental leave.", 0.40)]

def assemble(question, hits, minimum=0.5):
    seen, kept = set(), []
    for source, text, score in sorted(hits, key=lambda h: -h[2]):
        if score >= minimum and text not in seen:                 # drop weak and duplicate passages
            kept.append((source, text))
            seen.add(text)
    order = kept[0::2] + kept[1::2][::-1]                         # strongest first and last
    sources = "\n".join(f'<source id="{s}">{t}</source>' for s, t in order)
    return (f"Answer from the sources only. Cite the id. If they do not say, answer 'not in the sources'.\n"
            f"{sources}\nQuestion: {question}")

print(assemble("How much leave carries over?", hits))
```

```output
Answer from the sources only. Cite the id. If they do not say, answer 'not in the sources'.
<source id="handbook#leave">24 days of paid leave a year.</source>
<source id="handbook#carry">Up to 5 unused days carry over to March.</source>
Question: How much leave carries over?
```

## Reading the prompt

Four hits went in and two sources came out. The copy of the leave passage was dropped as a duplicate (same text), and the parental passage fell below the 0.5 minimum. With only two left, the stronger comes first. The score cut is the risky step: set it too high and the needed passage disappears without any error, so log what was dropped as well as what was sent.

## Seeing the ordering

With only two passages the ordering has nothing to do. With six, the same line of code gives:

```python
ranked = ["1st", "2nd", "3rd", "4th", "5th", "6th"]          # best first
print(ranked[0::2] + ranked[1::2][::-1])
```

```output
['1st', '3rd', '5th', '6th', '4th', '2nd']
```

The two best sit at the start and the end, and the weakest in the middle, where a long context is most likely to be skimmed ([[Context Rot and Lost-in-the-Middle Effects]]). How much this matters varies between models, so test it on yours. Keep chunks that belong to one document together even if that breaks the pattern.

## The points that matter

* **Label** each passage, so it can be cited and told apart from instructions.
* **Remove duplicates** and weak matches.
* Keep related chunks of one document together and in order.
* Put the **question after** long material.
* Say what to do when the sources are silent.

## Practise

<details><summary>Why is "not in the sources" worth writing into the instructions?</summary>
Without a permitted way to decline, the model tends to answer anyway.
</details>

## Key terms

* **Delimiter:** markup that marks where each passage begins and ends.
