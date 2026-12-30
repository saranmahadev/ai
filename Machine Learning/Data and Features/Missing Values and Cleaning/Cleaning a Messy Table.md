Cleaning is detective work: look, find what cannot be true, decide, and write the decision down in code.

**You need:** [[Missing Values and Cleaning]].

## The raw data

```python
import numpy as np
raw = """id,city,age,income
1,Paris,34,"42,000"
2,paris ,29,38000
3,Tokyo,-1,51000
4,Tokyo,45,
5,Oslo,230,47000
2,paris ,29,38000
6,OSLO,38,4400000"""
import csv, io
rows = list(csv.DictReader(io.StringIO(raw)))
print(len(rows), "rows;", sorted({r["city"] for r in rows}))
```

```output
7 rows; ['OSLO', 'Oslo', 'Paris', 'Tokyo', 'paris ']
```

Three cities appear as five.

## One rule at a time

```python
def number(text):
    text = text.replace(",", "").strip()
    return float(text) if text else np.nan

seen, clean = set(), []
for r in rows:
    if r["id"] in seen:                      # exact repeat of a record
        continue
    seen.add(r["id"])
    age, income = number(r["age"]), number(r["income"])
    if not 0 <= age <= 120:                  # impossible: -1 was a code for "unknown"
        age = np.nan
    clean.append({"id": int(r["id"]), "city": r["city"].strip().title(), "age": age, "income": income})

for r in clean:
    print(r)
```

```output
{'id': 1, 'city': 'Paris', 'age': 34.0, 'income': 42000.0}
{'id': 2, 'city': 'Paris', 'age': 29.0, 'income': 38000.0}
{'id': 3, 'city': 'Tokyo', 'age': nan, 'income': 51000.0}
{'id': 4, 'city': 'Tokyo', 'age': 45.0, 'income': nan}
{'id': 5, 'city': 'Oslo', 'age': nan, 'income': 47000.0}
{'id': 6, 'city': 'Oslo', 'age': 38.0, 'income': 4400000.0}
```

## Outliers

4,400,000 is possible, or two zeros too many. A rule based on the median spots it without being swayed by it.

```python
incomes = np.array([r["income"] for r in clean])
median = np.nanmedian(incomes)
spread = np.nanmedian(np.abs(incomes - median))
for r in clean:
    if abs(r["income"] - median) > 10 * spread:
        print("check by hand:", r["id"], r["income"])
```

```output
check by hand: 6 4400000.0
```

Flag it and ask; do not delete silently.

## Why code, not clicks

Each rule written as code can be read by a colleague, questioned and rerun when new rows arrive. A cell edited by hand leaves no trace of why.

## Then fill, and record

```python
for column in ("age", "income"):
    fill = float(np.nanmedian([r[column] for r in clean]))
    for r in clean:
        r[column + "_missing"] = int(np.isnan(r[column]))
        if r[column + "_missing"]:
            r[column] = fill
    print(column, "filled with", fill)
```

```output
age filled with 36.0
income filled with 47000.0
```

(In a real project the median comes from the training rows only.)

## Keep the raw file

Never edit data by hand in place. A script from the raw file can be rerun, reviewed and corrected.

## Practise

<details><summary>Why is -1 dangerous as a code for unknown?</summary>
It is a valid-looking number, so averages and models treat it as an age.
</details>

## Key terms

* **Outlier:** a value far from the rest.
* **Sentinel value:** a special number standing for "unknown".
