In **agentic** retrieval the model controls the search: it chooses a source, writes queries, reads results and decides what to do next.

**You need:** [[Corrective RAG]] and [[Tool-Augmented Reasoning (ReAct-Style)]].

## A loop with several tools

The decisions are scripted here; in practice a model makes them:

```python
documents = {"leave": "Paid leave is 24 days a year.", "travel": "Meal limit is 1500 rupees a day."}
database = {"leave used by Asha": 9}

def search_documents(topic):
    return documents.get(topic, "nothing found")

def query_database(what):
    return database.get(what, "no rows")

plan = [("search_documents", "leave"), ("query_database", "leave used by Asha")]
notes = []
for step, (tool, argument) in enumerate(plan[:4], 1):                     # never more than 4 steps
    result = {"search_documents": search_documents, "query_database": query_database}[tool](argument)
    notes.append(result)
    print(f"step {step}: {tool}({argument!r}) → {result}")
allowed = int(notes[0].split()[3])
print(f"Asha has {allowed - notes[1]} days of leave left.")
```

```output
step 1: search_documents('leave') → Paid leave is 24 days a year.
step 2: query_database('leave used by Asha') → 9
Asha has 15 days of leave left.
```

Neither source alone could answer.

## The price

More model calls, variable delay and cost, and more ways to go wrong. Retrieved text can carry instructions that try to redirect the agent ([[Security and Data Leakage in RAG]]).

## Not worth it when

One search answers the question. Start with a fixed pipeline; add autonomy only where your failures need it ([[Agents]]).

## Practise

<details><summary>How do you evaluate it?</summary>
On final answers, and also on the trace: which tools, how many steps, and what it cost.
</details>

## Key terms

* **Trace:** the record of an agent's steps.
