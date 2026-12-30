Documents are cut into **chunks** so that retrieval can return the relevant part alone. Where you cut matters.

**You need:** [[Parsing Documents for Retrieval]].

![Fixed-size cuts fall mid-sentence; recursive cuts follow paragraphs and sentences.](_figures/cuts.svg)

## Why chunk at all

One vector summarises one piece of text. Embed a whole handbook and the vector is an average of every topic, close to nothing in particular. Embed single words and each has no context. A chunk should be about **one thing** and make sense read alone, because the model will see it without its neighbours.

## Two methods

**Fixed-size:** every n characters or tokens. **Recursive:** split on the biggest natural break first (paragraph, then sentence, then word), only as far as needed to fit.

```python
text = ("Employees receive 24 days of paid leave each year. Unused leave of up to 5 days carries over.\n\n"
        "New parents receive 26 weeks of paid leave. Notify your manager 8 weeks before.")

def fixed(text, size):
    return [text[i:i + size] for i in range(0, len(text), size)]

def recursive(text, size, separators=("\n\n", ". ", " ")):
    if len(text) <= size:
        return [text]
    sep, rest = separators[0], separators[1:]
    pieces = [p for p in text.split(sep) if p]
    if len(pieces) == 1:
        return recursive(text, size, rest)
    chunks = []
    for piece in pieces:
        piece = piece + (sep.strip() if sep == ". " and not piece.endswith(".") else "")
        if chunks and len(chunks[-1]) + len(piece) + 1 <= size:
            chunks[-1] += " " + piece                      # glue small neighbours together
        else:
            chunks += recursive(piece, size, rest) if len(piece) > size else [piece]
    return chunks

for name, method in (("fixed", fixed), ("recursive", recursive)):
    print(name)
    for chunk in method(text, 100):
        print("   ", repr(chunk))
```

```output
fixed
    'Employees receive 24 days of paid leave each year. Unused leave of up to 5 days carries over.\n\nNew p'
    'arents receive 26 weeks of paid leave. Notify your manager 8 weeks before.'
recursive
    'Employees receive 24 days of paid leave each year. Unused leave of up to 5 days carries over.'
    'New parents receive 26 weeks of paid leave. Notify your manager 8 weeks before.'
```

Fixed cuts break words and sentences. Recursive chunks are uneven but readable.

## Reading the output

The fixed cut at 100 characters ends with "New p", so the fact about parental leave begins in one chunk and ends in another. A question about new parents may retrieve a fragment that starts with "arents receive". The recursive method tried paragraphs first, and both fit within 100 characters, so each topic stayed whole. When a paragraph is too long it falls back to sentences, then words.

## In practice

Measure size in the **tokens** of your embedding model, which has a maximum input; text beyond it is silently cut off. A few hundred tokens is a common start, and libraries such as LangChain's splitters implement the recursive method.

## Practise

<details><summary>Why can a chunk that is too large hurt retrieval?</summary>
Its single vector mixes many topics and matches none of them well.
</details>

## Key terms

* **Chunk:** a piece of a document indexed and retrieved as a unit.
