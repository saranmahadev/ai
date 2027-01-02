A photo of a receipt is obvious to you: shop, date, total. To a computer it is a grid of coloured dots. Getting the text out is called **OCR**, optical character recognition. It's older than most of AI, and the letters are no longer the hard part.

**You need:** [[Object Detection and Segmentation]] and [[The Convolution Operation]].

## Three jobs

1. **Find** the lines of text. This is detection, with long, thin and sometimes slanted boxes.
2. **Read** each line.
3. **Put it in order.** Which line comes after which? What belongs to which column?

Mistakes in the third are the most annoying. Every word is right, and the text is nonsense.

## Reading a line without cutting it up

Early systems cut a line into letters, and named each one. But where does "rn" end and "m" begin?

Better: slide along the line, and at each narrow strip say which letter is under it, or "none". A wide letter covers several strips, so it's reported several times. Then clean up: **merge repeats, and drop the nones**.

```python
def clean(strips, none="-"):
    out = []
    for previous, c in zip([None] + list(strips), strips):
        if c != previous and c != none:
            out.append(c)
    return "".join(out)
for s in ("--TTT-oo--tt-aa-ll--", "--ccooff-fe-ee--", "--ccoofffeee--"):
    print(s, "→", clean(s))
```

```output
--TTT-oo--tt-aa-ll-- → Total
--ccooff-fe-ee-- → coffee
--ccoofffeee-- → cofe
```

The second and third show why the "none" is needed. Without one between them, two f's in a row can't be told from one long one. Training works out by itself which strip belongs to which letter. This is called **CTC**, and the same method is used for speech.

## How wrong is it?

Count the smallest number of letters to insert, delete or change to get the right text, and divide by its length: the **character error rate**.

```python
def edits(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, z in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != z)))
        row = new
    return row[-1]
true, read = "Total 118.50", "Tota1 118.S0"
print("wrong letters:", edits(read, true), "of", len(true), f"= {edits(read, true) / len(true):.0%}")
p = 0.99
print(f"99% of letters right: a 10-digit account number is right {p ** 10:.0%} of the time, a page of 2000 letters has {2000 * (1 - p):.0f} mistakes")
```

```output
wrong letters: 2 of 12 = 17%
99% of letters right: a 10-digit account number is right 90% of the time, a page of 2000 letters has 20 mistakes
```

So 99% isn't good enough for account numbers. Use what you **know**: account numbers contain check digits, dates have a form, and the items on a bill must add up to the total. Such rules catch mistakes that no reader of letters can see.

## The order of a page

Two columns, read straight across:

```python
lines = [(10, 0, "The cat"), (200, 2, "Dogs"), (10, 20, "sat on"), (200, 22, "bark at"), (10, 40, "the mat."), (200, 42, "night.")]
across = " ".join(t for x, yy, t in sorted(lines, key=lambda l: (l[1] // 10, l[0])))
columns = " ".join(t for x, yy, t in sorted(lines, key=lambda l: (l[0] // 100, l[1])))
print("across:    ", across); print("by column: ", columns)
```

```output
across:     The cat Dogs sat on bark at the mat. night.
by column:  The cat sat on the mat. Dogs bark at night.
```

A rule such as "columns first" works until it meets a table, a footnote or a box in the margin. So networks are trained to divide the page into blocks (heading, paragraph, table, picture) and to put them in order.

## One model for everything

Today large models that take pictures **and** text read a whole page at once, and write it out with headings and tables. They understand context: they know that "l8.5O" after a currency sign is 18.50.

That's also their danger. A classic reader makes **ugly** mistakes, such as `Tota1`. A language model makes **plausible** ones: a clean number that isn't on the page, or a smudged line silently completed. You don't see them by looking at the text.

So for anything that counts:

* compare the result with a classic reader, and look at every difference;
* check totals and check digits;
* keep the picture beside the text, so a person can look.

## Practise

<details><summary>A scan of a contract reads perfectly, but sentences break off and go on elsewhere. What is wrong?</summary>
The order. Two columns were read straight across.
</details>

<details><summary>Why is a wrong but plausible amount worse than "1I8.S0"?</summary>
The second catches the eye, and any rule for numbers rejects it. The first goes through.
</details>

## Key terms

* **OCR:** turning pictures of text into text.
* **CTC:** reading a line strip by strip, then merging repeats and dropping blanks.
* **Character error rate:** the share of letters that must be corrected.
* **Reading order:** the sequence in which the parts of a page belong.
