A citation lets a reader **check** an answer. It is only worth something if the cited passage really says it.

**You need:** [[Dense Retrieval]].

## Verify citations in code

```python
import re
sources = {"leave": "Employees get 24 days of paid leave each year.",
           "remote": "Staff may work remotely up to 3 days a week."}
answer = ("You get 24 days of paid leave [leave]. You may work remotely 5 days a week [remote]. "
          "Unused leave is paid out in cash [payroll].")

for sentence, ref in re.findall(r"([^.\[]+) \[(\w+)\]", answer):
    if ref not in sources:
        verdict = "cites a source that does not exist"
    else:
        missing = [n for n in re.findall(r"\d+", sentence) if n not in sources[ref]]
        verdict = f"number(s) {missing} not in the source" if missing else "numbers check out"
    print(f"[{ref}] {verdict}: {sentence.strip()}")
```

```output
[leave] numbers check out: You get 24 days of paid leave
[remote] number(s) ['5'] not in the source: You may work remotely 5 days a week
[payroll] cites a source that does not exist: Unused leave is paid out in cash
```

Models can invent identifiers and attach real ones to claims they do not support. Cheap checks catch some; a model or person must judge meaning.

```bench
id: citation-attribution
title: Match claims to sources
fallback: Adjust the support threshold and see which claims keep a citation.
```

## Design

Cite short, specific passages; link to the original at the exact place; show the quoted text on demand. [ALCE (Gao and others, 2023)](https://arxiv.org/abs/2305.14627) measures citation quality, and found much room for improvement.

## Practise

<details><summary>Why is a list of sources at the end weaker than inline citations?</summary>
The reader cannot tell which claim rests on which source.
</details>

## Key terms

* **Attribution:** showing what evidence a statement rests on.
