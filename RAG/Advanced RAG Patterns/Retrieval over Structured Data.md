"How many orders over 5,000 last month?" has an exact answer in a **database**. Retrieving a few rows as text cannot count or add.

**You need:** [[Handling Tables, Code and Structured Content]].

## Why search fails here

Retrieval returns a **few** similar rows. A count, a sum or a maximum needs **all** matching rows. A model given ten of four hundred orders will add up ten and report it as the total.

So the model writes a query and the database does the arithmetic.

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

## Reading the result, and where it goes wrong

The answer, 2 orders totalling 3,000, comes from every row that matches the condition. The usual failures are in the meaning of the query, not its syntax: the wrong date column, cancelled orders included, "last month" read as the last 30 days, or a join that counts rows twice. Give the model the table descriptions and definitions of business terms, and keep a set of questions with known answers to test against.

## A query that runs and is wrong

The question: total Pune claims over 1000 that have a receipt. Asha attached two files.

```python
db.execute("CREATE TABLE receipts (employee TEXT, file TEXT)")
db.executemany("INSERT INTO receipts VALUES (?, ?)", [("Asha", "a1.jpg"), ("Asha", "a2.jpg"), ("Meera", "m1.jpg")])
joined = """SELECT SUM(amount) FROM claims JOIN receipts USING (employee)
            WHERE city = 'Pune' AND amount > 1000"""
exists = """SELECT SUM(amount) FROM claims c WHERE city = 'Pune' AND amount > 1000
            AND EXISTS (SELECT 1 FROM receipts r WHERE r.employee = c.employee)"""
print("join:  ", db.execute(joined).fetchone()[0])
print("exists:", db.execute(exists).fetchone()[0])
```

```output
join:   4400
exists: 3000
```

The join repeats Asha's claim once per file, so it is counted twice: 4400 instead of 3000. The SQL is valid and the number looks plausible. Only a test with a known answer catches it.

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
