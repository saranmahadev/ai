Retrieval can only find what parsing preserved. A PDF stores **where ink goes**, not paragraphs, so extracted text is often a mess.

**You need:** [[Anatomy of a RAG Pipeline]].

## A messy page, cleaned

This is what a PDF text extractor typically returns (the document is made up):

```python
raw = """ACME Ltd — Staff Handbook            CONFIDENTIAL
4. Leave
4.1 Annual leave
Employees receive 24 days of paid leave each year. Un-
used leave of up to 5 days carries over until 31 March.
Page 12 of 40
\fACME Ltd — Staff Handbook            CONFIDENTIAL
4.2 Parental leave
New parents receive 26 weeks of paid leave. Notify your
manager at least 8 weeks before the expected date.
4.3 Sick leave
A doctor's note is required after 3 consecutive days of ab-
sence.
Page 13 of 40"""
import re
def clean(text):
    pages = []
    for page in text.split("\f"):
        lines = [l.strip() for l in page.split("\n")]
        lines = [l for l in lines if not re.match(r"(ACME Ltd|Page \d+ of)", l)]   # running header and footer
        pages.append("\n".join(lines))
    body = "\n".join(pages)
    body = re.sub(r"-\n(?=[a-z])", "", body)                  # re-join words split across lines
    return re.sub(r"(?<![.\n])\n(?=[a-z])", " ", body)        # re-join wrapped sentences

print(clean(raw))
```

```output
4. Leave
4.1 Annual leave
Employees receive 24 days of paid leave each year. Unused leave of up to 5 days carries over until 31 March.

4.2 Parental leave
New parents receive 26 weeks of paid leave. Notify your manager at least 8 weeks before the expected date.
4.3 Sick leave
A doctor's note is required after 3 consecutive days of absence.
```

Headers, footers and page breaks are gone; split words are whole again.

## What else goes wrong

| Problem | Remedy |
| --- | --- |
| two columns read across | a layout-aware parser |
| tables flattened into word soup | extract tables separately ([[Handling Tables, Code and Structured Content]]) |
| scanned pages with no text | OCR (optical character recognition) |
| text in images and charts | OCR or a vision-language model |
| HTML menus and adverts | keep the main content only |

```python no-run
import pymupdf                                  # one common PDF library
pages = [page.get_text() for page in pymupdf.open("handbook.pdf")]
```

## Check by looking

Read a sample of parsed output next to the originals, especially tables. Most mysterious retrieval failures start here.

## Practise

<details><summary>Why is a repeated header harmful?</summary>
It adds the same words to every chunk, which dilutes what makes each chunk different.
</details>

## Key terms

* **Parsing:** turning a file into clean text and structure.
