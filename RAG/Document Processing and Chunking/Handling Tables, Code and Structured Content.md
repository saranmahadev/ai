Prose splitters damage structured content: a table row without its header, or half a function, means little.

**You need:** [[Metadata Extraction and Enrichment]].

## Why these break

In prose, each sentence carries much of its own meaning. A table cell means something only together with its column and row headings, and a line of code only within its function. Splitting by length separates the value from what explains it.

## Tables: repeat the header

```python
table = [["city", "hotel limit", "meal limit"],
         ["Mumbai", "7000", "1800"],
         ["Pune", "5000", "1500"],
         ["Jaipur", "4500", "1400"]]
header, rows = table[0], table[1:]
for row in rows:
    print("Travel limits | " + "; ".join(f"{h}: {v}" for h, v in zip(header, row)))
```

```output
Travel limits | city: Mumbai; hotel limit: 7000; meal limit: 1800
Travel limits | city: Pune; hotel limit: 5000; meal limit: 1500
Travel limits | city: Jaipur; hotel limit: 4500; meal limit: 1400
```

Each line now stands alone. Large tables are better **queried** than retrieved ([[Retrieval over Structured Data]]).

## Code: split on its grammar

```python
import ast
source = """def leave_days(years):
    return 24 + min(years, 5)

class Expense:
    def total(self, meals):
        return sum(meals)
"""
for node in ast.parse(source).body:
    print(f"chunk: {type(node).__name__} {node.name}")
    print("   ", ast.get_source_segment(source, node).replace("\n", "\n    "))
```

```output
chunk: FunctionDef leave_days
    def leave_days(years):
        return 24 + min(years, 5)
chunk: ClassDef Expense
    class Expense:
        def total(self, meals):
            return sum(meals)
```

Whole functions and classes, with file path and name as metadata.

## Reading the output

Each table row became a sentence-like line naming its columns, so "hotel limit in Pune" now matches text that contains all three ideas. This suits lookups of one row. It does **not** help "which city has the highest limit?", which needs all rows compared: that is a query, not a search.

The code split gave one chunk per function and class. A very large class should be split again by method, keeping the class name with each piece.

## Lists, forms and figures

Keep a list with its introducing sentence; keep captions with figures; for images that carry meaning, store a description and the image ([[Multimodal RAG]]).

## Practise

<details><summary>A table is split after row 20. What is lost in the second part?</summary>
The column names, so the numbers cannot be interpreted.
</details>

## Key terms

* **Syntax-aware splitting:** cutting at the boundaries the format's own grammar defines.
