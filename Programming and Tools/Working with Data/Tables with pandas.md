Real data has column names, dates, missing entries and the odd typing error. **pandas** is made for that: a spreadsheet you control with code, so that each step is written down and can be repeated.

**You need:** [[NumPy Arrays]].

## Load it, then look

Nearly all trouble with data shows in the first minute, if you look. We write a small file so that the example is complete; normally you would have one.

```python
import io
import pandas as pd

file = io.StringIO("""date,shop,item,amount
2026-03-01,Pune,tea,240
2026-03-01,Goa,tea,180
2026-03-02,Pune,coffee,
2026-03-02,pune,tea,260
2026-03-03,Goa,coffee,9999
2026-03-03,Pune,coffee,310
""")
sales = pd.read_csv(file, parse_dates=["date"])        # usually: pd.read_csv("sales.csv", ...)

print(sales)
print()
print("missing:", sales.isna().sum().to_dict())
print("shops:  ", sales["shop"].unique().tolist())
print("amounts:", sales["amount"].min(), "to", sales["amount"].max())
```

```output
        date  shop    item  amount
0 2026-03-01  Pune     tea   240.0
1 2026-03-01   Goa     tea   180.0
2 2026-03-02  Pune  coffee     NaN
3 2026-03-02  pune     tea   260.0
4 2026-03-03   Goa  coffee  9999.0
5 2026-03-03  Pune  coffee   310.0

missing: {'date': 0, 'shop': 0, 'item': 0, 'amount': 1}
shops:   ['Pune', 'Goa', 'pune']
amounts: 180.0 to 9999.0
```

Three problems, found in three lines: a missing amount, "pune" counted as a separate shop, and a 9999 that somebody probably typed to mean "unknown". Had we gone straight to the average, we would have got one, and it would have been nonsense.

Four questions for every new table: how many rows, which columns have gaps, what distinct values do the text columns hold, and what are the smallest and largest numbers?

## Repair it in the open

```python
sales["shop"] = sales["shop"].str.strip().str.title()
sales["amount"] = sales["amount"].replace(9999, float("nan"))
clean = sales.dropna(subset=["amount"])
print(f"kept {len(clean)} of {len(sales)} rows")
```

```output
kept 4 of 6 rows
```

Always print how many rows you dropped. If it says "kept 12 of 50,000", you will want to know now and not after the report is out. And never edit the original file: the code is the record of what you changed.

Dropping is not always right. If amounts are missing *because* the shop was closed, leaving those rows out makes the shop look busier than it was (the [[Machine Learning]] course returns to this).

## Pick rows and columns

```python
print(clean[clean["shop"] == "Pune"][["date", "item", "amount"]])
print()
print(clean.loc[(clean["shop"] == "Pune") & (clean["amount"] > 250), "amount"].tolist())
```

```output
        date    item  amount
0 2026-03-01     tea   240.0
3 2026-03-02     tea   260.0
5 2026-03-03  coffee   310.0

[260.0, 310.0]
```

The condition makes a yes or no for each row, as in NumPy. Join conditions with `&` and `|`, each in its own parentheses. `.loc[rows, columns]` picks both at once, and it is also the safe way to **change** values: `sales.loc[rows, "amount"] = 0`.

## Split, calculate, combine

"Average **per** shop", "total **per** day": whenever you hear *per*, think `groupby`.

```python
print(clean.groupby("shop")["amount"].agg(["count", "mean", "sum"]))
```

```output
      count   mean    sum
shop
Goa       1  180.0  180.0
Pune      3  270.0  810.0
```

Ask for the **count** as well as the mean. Here Goa's average rests on a single sale. In a large table, the best and worst groups are very often just the smallest ones, where chance has had its way.

## Into a model

Models want numbers in an array, so the last step is usually `X = table[["a", "b"]].to_numpy()`. Text columns have to be turned into numbers first, which has its own traps.

## When it is too big

pandas keeps everything in memory. Read only the columns you need (`usecols=[...]`), and save in a format such as Parquet, which is smaller and remembers types. For tables larger than memory, ask a database to do the grouping and load only the result.

## Practise

<details><summary>clean.groupby("item")["amount"].mean() says coffee sells best. What would you look at before believing it?</summary>
The count per item. With one or two sales, the average says little.
</details>

<details><summary>A column of prices has type text. What is the likely cause?</summary>
At least one entry is not a plain number, such as "1,200" or "n/a". Find those entries with pd.to_numeric(column, errors="coerce").isna().
</details>

## Key terms

* **DataFrame:** a table with named columns, each of one type.
* **Group by:** splitting rows by a value, calculating for each group, and combining the results.
