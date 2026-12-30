"How many orders over 5,000 last month?" has an exact answer in a **database**. Retrieving a few rows as text cannot count or add.

**You need:** [[Handling Tables, Code and Structured Content]].

## Query, do not retrieve

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE claims (employee TEXT, city TEXT, amount INTEGER)")
db.executemany("INSERT INTO claims VALUES (?, ?, ?)",
               [("Asha", "Pune", 1400), ("Ravi", "Mumbai", 1900), ("Meera", "Pune", 1600), ("Kabir", "Pune", 900)])
# a model writes this from the question "total Pune claims over 1000"
sql = "SELECT COUNT(*), SUM(amount) FROM claims WHERE city = ? AND amount > ?"
print(db.execute(sql, ("Pune", 1000)).fetchone())
```

```output
(2, 3000)
```

```bench
id: structured-query-vs-chunks
title: Count with a query or with chunks
fallback: Change the table size and compare an exact query with retrieving only a few rows.
```

## Safety

A model-written query is untrusted: use a **read-only** account limited to permitted tables and rows, set timeouts and row limits, and show the query. Check that it means what was asked.

## Not worth it when

The information is prose. Many systems **route**: numbers to the database, explanations to documents.

## Practise

<details><summary>Why is "top 5 rows by similarity" wrong for a total?</summary>
A total needs every matching row.
</details>

## Key terms

* **Text-to-SQL:** producing a database query from a question.
