Give a capable model a folder and a search command, and let it look for itself. No chunks, no vectors, nothing to keep up to date. For some collections this beats a carefully built index, and for others it is hopeless.

**You need:** [[Agentic Retrieval]] and [[Where Word Matching Fails]].

## How a person does it

Looking for a setting in an unfamiliar project, you would not ask for "the five most similar paragraphs". You would search for a likely word, see which files turn up, open one, notice the real name of the thing, and search for **that**.

An agent with three tools can do the same: **list** the files, **search** for a pattern (the command is called `grep`), and **read** part of a file. Coding agents work this way, and since about 2025 many teams have done the same for documents.

## One question, three steps

The model's choices are scripted here. The files and the searches are real.

```python
import re
files = {
    "handbook/travel.md": "# Travel\nMeals are covered by the per diem (see finance/rates.csv).\nBook trains through the portal.",
    "handbook/leave.md": "# Leave\n24 days a year.",
    "finance/rates.csv": "city,per_diem\nPune,1500\nMumbai,1800",
}

def search(pattern):
    hits = [(f, n, line) for f, text in files.items() for n, line in enumerate(text.split("\n"), 1) if re.search(pattern, line, re.I)]
    return hits or "no matches"

def read(name):
    return files[name]

print("Question: how much can I spend on food in Mumbai?\n")
for call, result in (("search('food')", search("food")), ("search('meal')", search("meal")),
                     ("read('finance/rates.csv')", read("finance/rates.csv"))):
    print(call, "→", result)
```

```output
Question: how much can I spend on food in Mumbai?

search('food') → no matches
search('meal') → [('handbook/travel.md', 2, 'Meals are covered by the per diem (see finance/rates.csv).')]
read('finance/rates.csv') → city,per_diem
Pune,1500
Mumbai,1800
```

The first search fails, since the handbook says "meals". An index with good vectors would have found it at once. But look at what comes next. The line it finds **points to another file**, and the agent follows. Similarity search would hardly have returned a table of numbers for a question about food.

It is [[Multi-Hop and Iterative Retrieval]], with the model deciding each hop.

## What you gain

* **Always current.** A file changed a minute ago is searched as it is now.
* **Whole context.** It reads the section, not a fragment.
* **Exact matches** for names, codes and numbers.
* **Nothing to build,** and the trail of searches explains how the answer was found.

## What you pay

Each step is a model call, and everything read fills the context.

```python
def cost(steps, tokens_per_step, price=3.0):                      # dollars per million input tokens, illustrative
    read = sum(2000 + tokens_per_step * k for k in range(1, steps + 1))    # each call rereads what came before
    return read, read * price / 1e6

for name, steps, size in (("one search in an index", 1, 2500), ("agent, 4 steps", 4, 1500), ("agent, 15 steps", 15, 1500)):
    tokens, dollars = cost(steps, size)
    print(f"{name:24} {tokens:8,} tokens read   ${dollars:.3f} per question")
```

```output
one search in an index      4,500 tokens read   $0.013 per question
agent, 4 steps             23,000 tokens read   $0.069 per question
agent, 15 steps           210,000 tokens read   $0.630 per question
```

Seconds turn into half a minute, and cents into tens of cents. For a programmer's question that is nothing. For a shop's help page with a million visitors it is out of the question.

## When each one wins

| | Agent with search tools | Index |
| --- | --- | --- |
| Size of the collection | up to some thousands of files | millions of documents |
| Words used | consistent, technical: code, configuration, contracts | many ways of saying the same |
| Changes | constantly | now and then |
| Questions | few, difficult, several steps | many, simple, fast |
| Other languages, scans, pictures | poor | possible |

The middle way is usually best: give the agent **both**, an index as one tool among others. A quick vector search finds the neighbourhood, and reading and searching do the rest.

## Where it goes wrong

* **Wrong word, wrong conclusion.** Three searches find nothing, and the agent reports "the documents do not say". Tell it to try synonyms and to list what it searched for.
* **Too many matches.** A search for "user" returns 4,000 lines. The tool should cut the list, and say **how many** there were.
* **Permissions.** The search must run with the rights of the person asking, and not with the agent's ([[Security and Data Leakage in RAG]]).
* **Files that give orders.** Anything it reads can contain instructions aimed at it.

## Before you choose

Take thirty real questions. Let an agent with plain search tools try them, which takes an afternoon to set up. If it answers well enough at a price you can pay, you have been spared building an index. If not, its failures tell you what the index must do better.

## Practise

<details><summary>Why does this work so well for code?</summary>
Names in code are exact and used consistently, files refer to each other explicitly, and everything changes too often for an index to stay fresh.
</details>

<details><summary>Customers ask a clothing shop questions in everyday words, thousands a day. Which approach?</summary>
An index with search by meaning. Wording varies widely, and speed and price per question matter.
</details>

## Key terms

* **grep:** a command that lists the lines in files that match a pattern.
* **Agentic search:** letting a model choose and repeat searches until it has what it needs.
