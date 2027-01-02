You have ten thousand support messages and need every order number in them. You know none of the numbers. You do know their **shape**: two capital letters, a dash, four digits. A **regular expression** describes a shape, and finds everything that fits.

**You need:** [[Lists and Dictionaries]] and [[Writing Functions]].

## Say the shape

```python
import re
message = "Order AB-1042 never came, but ZX-0007 did. My old one was ab-9999."
print(re.findall(r"[A-Z]{2}-\d{4}", message))
```

```output
['AB-1042', 'ZX-0007']
```

Read the pattern from left to right: one of the letters A to Z, twice; a dash; a digit, four times. The `r` in front stops Python from treating the backslash as something special.

`ab-9999` was left out, since its letters are small. Whether that is right depends on your customers, and not on Python.

## The pieces

| Write | Means |
| --- | --- |
| `\d` `\w` `\s` | a digit, a letter or digit, a space |
| `[abc]` `[^abc]` | one of these, none of these |
| `.` | any one character |
| `+` `*` `?` | one or more, any number, perhaps one |
| `{4}` | exactly four |
| `\b` | the edge of a word |
| `(...)` | keep this part |
| `\.` | a real full stop |

With these you can read nearly all patterns you come across.

## Take a line apart

Round brackets pick out parts, and can give them names:

```python
line = "2026-12-30 18:47:01 ERROR batch 312: loss is nan"
pattern = r"(?P<day>\d{4}-\d{2}-\d{2}) \S+ (?P<level>\w+) batch (?P<batch>\d+)"
m = re.search(pattern, line)
print(m.groupdict())
print(re.search(pattern, "all is well"))
```

```output
{'day': '2026-12-30', 'level': 'ERROR', 'batch': '312'}
None
```

No match gives `None`. Always check for it, or the next line fails with a puzzling error.

`re.sub` **replaces**. This is a common first step before text may be used for training:

```python
text = "Write to asha@example.com or call 020 7946 0958."
text = re.sub(r"\S+@\S+\.\w+", "[email]", text)
text = re.sub(r"\b\d[\d ]{7,}\d\b", "[phone]", text)
print(text)
```

```output
Write to [email] or call [phone].
```

## Greedy

By default, `+` and `*` take as much as they can:

```python
html = "<b>one</b> and <b>two</b>"
print(re.findall(r"<b>.*</b>", html))
print(re.findall(r"<b>.*?</b>", html))
```

```output
['<b>one</b> and <b>two</b>']
['<b>one</b>', '<b>two</b>']
```

The question mark after `*` makes it take as **little** as it can. Forgetting it is the most common mistake of all.

## Where patterns end

A pattern describes shape and knows nothing of meaning.

* `\d{2}/\d{2}/\d{4}` finds 99/99/2026 as well.
* The email pattern above misses unusual addresses, and there is no short one that is right for all of them.
* Names, places and opinions have no shape. For those you need a model.
* HTML and code are nested. Use a parser made for them.

So test a pattern on two lists: things it must find, and things it must **not** find. The second is the one people forget.

```python
pattern = re.compile(r"\b[A-Z]{2}-\d{4}\b")
must, must_not = ["AB-1042", "see AB-1042."], ["AB-10423", "XAB-1042", "AB 1042"]
print(all(pattern.search(t) for t in must), not any(pattern.search(t) for t in must_not))
```

```output
True True
```

Here `\b` earns its place. Without it, the pattern would find an order number inside `XAB-1042`.

## Practise

<details><summary>Write a pattern for prices such as €12 and €3.50.</summary>
<code>€\d+(?:\.\d{2})?</code>: the sign, one or more digits, and perhaps a stop with two digits. <code>(?:...)</code> groups without keeping.
</details>

<details><summary>You replaced all emails with a regular expression. Is the data now anonymous?</summary>
No. Names, addresses and unusual details remain. It removes one kind of clue.
</details>

## Key terms

* **Regular expression:** a short description of a shape of text.
* **Greedy:** matching as much as possible.
* **Group:** a part of a pattern in brackets, which can be taken out.
