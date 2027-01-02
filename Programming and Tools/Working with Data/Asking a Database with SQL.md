Most of the world's tables don't live in files. They live in databases, which are too big to load and are changing all the time. You don't fetch the data and count. You **ask the database**, in a language called SQL, and it sends back the answer.

**You need:** [[Tables with pandas]] and [[Joining Tables]].

## Say what you want

SQL describes the result, and leaves the how to the database. Python brings a small database along, so you can try it here.

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
    CREATE TABLE customers (id INTEGER, name TEXT, city TEXT);
    CREATE TABLE orders (id INTEGER, customer_id INTEGER, amount REAL, day TEXT);
    INSERT INTO customers VALUES (1,'Asha','Pune'), (2,'Ben','Leeds'), (3,'Chen','Pune'), (4,'Dana','Oslo');
    INSERT INTO orders VALUES (1,1,120,'2026-11-02'), (2,1,80,'2026-12-05'), (3,2,45,'2026-12-09'),
                              (4,3,300,'2026-12-20'), (5,3,NULL,'2026-12-21');
""")
def ask(sql, values=()):
    for row in db.execute(sql, values):
        print(row)

ask("SELECT name, city FROM customers WHERE city = 'Pune' ORDER BY name")
```

```output
('Asha', 'Pune')
('Chen', 'Pune')
```

`SELECT` names the columns, `FROM` the table, `WHERE` the rows to keep, and `ORDER BY` the order.

## Count and add

```python
ask("""
    SELECT c.city, COUNT(*) AS orders, SUM(o.amount) AS total
    FROM orders o JOIN customers c ON c.id = o.customer_id
    WHERE o.day >= '2026-12-01'
    GROUP BY c.city
    HAVING total > 50
    ORDER BY total DESC
""")
```

```output
('Pune', 3, 380.0)
```

Read it in the order in which it is worked out, and not in which it is written: **join** the tables, keep the **rows** you want, make **groups**, add up each group, keep the **groups** you want, and sort.

`WHERE` filters rows before the grouping, and `HAVING` filters groups after it. Leeds had one order, for 45, and fell at the last hurdle.

## The same words as in pandas

| SQL | pandas |
| --- | --- |
| `WHERE x > 5` | `df[df.x > 5]` |
| `GROUP BY city` | `df.groupby("city")` |
| `JOIN ... ON` | `df.merge(...)` |
| `LIMIT 10` | `df.head(10)` |

The difference is where the work happens. The database reads a billion rows and sends you twelve. So filter and add up in SQL, and bring only the result to Python: `pd.read_sql(query, connection)`.

## Nothing is not zero

One order has no amount. It is `NULL`, "unknown", and it behaves oddly:

```python
ask("SELECT COUNT(*), COUNT(amount), AVG(amount) FROM orders")
ask("SELECT COUNT(*) FROM orders WHERE amount > 100 OR amount <= 100")
```

```output
(5, 4, 136.25)
(4,)
```

There are five orders, and only four with an amount. The average ignores the unknown one. And the second question, which seems to cover every possible amount, finds only four rows: unknown is neither above 100 nor below it. Ask for it by name, with `amount IS NULL`.

## Customers without orders

`JOIN` keeps only matches. Dana never ordered, and would disappear from the report without a word. `LEFT JOIN` keeps every customer:

```python
ask("""
    SELECT c.name, COUNT(o.id) FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id
    GROUP BY c.id ORDER BY c.id
""")
```

```output
('Asha', 2)
('Ben', 1)
('Chen', 2)
('Dana', 0)
```

Notice `COUNT(o.id)`. With `COUNT(*)`, Dana would have got a 1, for the one row that says she has nothing.

## Never glue text into a query

```python
name = "x' OR '1'='1"                         # typed by a visitor
print("glued together:")
ask(f"SELECT name FROM customers WHERE name = '{name}'")
print("passed separately:")
ask("SELECT name FROM customers WHERE name = ?", (name,))
```

```output
glued together:
('Asha',)
('Ben',)
('Chen',)
('Dana',)
passed separately:
```

The visitor's text became part of the **question**, and the database handed over everybody. Passed separately, it was just an odd name that nobody has. This is **SQL injection**, one of the oldest ways to break into a system. Pass values separately, always. It matters just as much when a language model writes the query.

## Practise

<details><summary>How would you find the city with the most customers?</summary>
<code>SELECT city, COUNT(*) AS n FROM customers GROUP BY city ORDER BY n DESC LIMIT 1</code>
</details>

<details><summary>A total after a join is twice what it should be. What is the first suspect?</summary>
One order matched two rows in the other table, so it was counted twice. Count the rows before and after the join ([[Joining Tables]]).
</details>

## Key terms

* **SQL:** the language for asking questions of databases.
* **NULL:** a missing value. It equals nothing, not even another NULL.
* **SQL injection:** input that changes the meaning of a query because it was pasted into it.
