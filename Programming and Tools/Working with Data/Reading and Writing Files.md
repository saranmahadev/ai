Variables vanish when the program ends. Anything worth keeping goes into a **file**. Three formats cover most of what you will meet in AI, and each has its own way of losing information.

**You need:** [[Lists and Dictionaries]] and [[Writing Functions]].

## Open, use, close

```python
import pathlib, tempfile
folder = pathlib.Path(tempfile.mkdtemp())        # a scratch folder for this lesson
path = folder / "notes.txt"

with open(path, "w", encoding="utf-8") as f:     # "w" writes, and wipes what was there
    f.write("first line\n")
    f.write("zweite Zeile: schön\n")

with open(path, encoding="utf-8") as f:          # reading is the default
    for line in f:
        print(repr(line))
```

```output
'first line\n'
'zweite Zeile: schön\n'
```

`with` closes the file for you, even if an error happens in between. Without closing, the last lines may never reach the disk.

Two things to notice. Each line still has its `\n` at the end, which `line.strip()` removes. And `encoding="utf-8"` says how letters are turned into bytes. Leave it out, and `schön` may come out as `schÃ¶n` on someone else's computer.

## CSV: a table as text

One row per line, commas in between. Every tool can read it.

```python
import csv
rows = [{"name": "Asha", "code": "007", "score": 9.5}, {"name": "Lee, Jr.", "code": "012", "score": 7}]
with open(folder / "people.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["name", "code", "score"])
    w.writeheader(); w.writerows(rows)

print((folder / "people.csv").read_text())
back = list(csv.DictReader(open(folder / "people.csv", encoding="utf-8")))
print(back[1])
```

```output
name,code,score
Asha,007,9.5
"Lee, Jr.",012,7

{'name': 'Lee, Jr.', 'code': '012', 'score': '7'}
```

The comma in "Lee, Jr." was handled by quotes. Splitting the line at commas yourself would have broken it, so use the library.

But look at the score: it went in as the number 7 and came back as the **text** `'7'`. CSV doesn't store types. pandas guesses them, and may guess wrongly: it would turn the code `007` into the number 7.

## JSON: nested data

Settings, results and the replies of web services are mostly JSON. It looks like Python's dictionaries and lists, and keeps numbers as numbers.

```python
import json
config = {"model": "small", "rate": 3e-4, "layers": [64, 32], "notes": None, 5: "five"}
text = json.dumps(config, indent=1)
back = json.loads(text)
print(back)
print("the same?", back == config)
```

```output
{'model': 'small', 'rate': 0.0003, 'layers': [64, 32], 'notes': None, '5': 'five'}
the same? False
```

Nearly. JSON allows only text as keys, so the 5 became `"5"`. Tuples turn into lists, and NumPy numbers are refused outright: convert them with `float(x)` or `x.tolist()`.

For many records, put **one JSON object on each line**. This is called JSON Lines, and nearly all training data for language models comes in it. You can read it line by line without loading it all, and add to it while a program runs.

## Binary formats: big and exact

Text is slow for large tables and arrays. `np.save` keeps an array exactly as it is, and **Parquet** does so for tables, with types and compression.

One format calls for care: **pickle** (`.pkl`, and older model files ending in `.pt`) can store any Python object. Loading one can also **run any code** hidden in it. Never load a pickle from a stranger.

## Don't lose what you have

Writing destroys the old content the moment the file is opened. If the program dies halfway, both versions are gone. Write to a new name, and then rename:

```python
import os
def save_safely(path, text):
    temporary = str(path) + ".tmp"
    with open(temporary, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(temporary, path)          # either the old file or the complete new one, never half

save_safely(folder / "result.json", json.dumps({"accuracy": 0.93}))
print((folder / "result.json").read_text())
```

```output
{"accuracy": 0.93}
```

## Practise

<details><summary>You want to log one result after each of 200 experiments. Which format?</summary>
JSON Lines, opened with mode <code>"a"</code> (append). Each result is one line, and a crash loses nothing that was already written.
</details>

<details><summary>Postcodes such as 01234 arrive as 1234. Where did the zero go?</summary>
A program reading the CSV took them for numbers. Tell it that the column is text, for example <code>pd.read_csv(path, dtype={"postcode": str})</code>.
</details>

## Key terms

* **Encoding:** the rule that turns letters into bytes. Use UTF-8.
* **CSV:** a table as plain text, without types.
* **JSON:** nested data as plain text. **JSON Lines** has one record per line.
* **Pickle:** Python's own format for objects, unsafe to load from strangers.
