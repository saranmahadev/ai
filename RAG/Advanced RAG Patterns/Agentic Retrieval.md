In **agentic** retrieval the model controls the search: it chooses a source, writes queries, reads results and decides what to do next.

**You need:** [[Corrective RAG]] and [[Tool-Augmented Reasoning (ReAct-Style)]].

## What changes

A pipeline runs the same steps for every question. An agent chooses: which source, what query, whether to search again, when to stop. It is a single call turned into a loop, applied to looking things up, which is where the [[Agents]] course begins.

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

## Reading the trace

The policy document gives the total entitlement and the database gives days used. The answer, 15, is the difference: neither source contains it. Note the assumption: "leave used" must mean the same kind of leave, over the same year, as the policy. An agent will happily subtract mismatched numbers, so tool results should say what they measure and the answer should show its sources and working.

## Knowing when to stop

A model left to choose its own searches can circle: it rewords a query, gets nothing, and rewords it back.

```python
def agent(queries, limit=4):
    tried = []
    for query in queries:
        if query in tried:
            return f"stopped: repeating {query!r}"
        if len(tried) == limit:
            return f"stopped: {limit} searches without an answer"
        tried.append(query)
        if search_documents(query) != "nothing found":
            return f"answered after {len(tried)} search(es)"
    return "stopped: no more ideas"

print(agent(["holiday", "leave"]))
print(agent(["holiday", "vacation", "holiday", "vacation"]))
print(agent(["pets", "animals", "dogs", "cats", "office pets"]))
```

```output
answered after 2 search(es)
stopped: repeating 'holiday'
stopped: 4 searches without an answer
```

Both guards belong in ordinary code, not in the prompt: a limit on the number of steps, and a check for repeats. When either fires, the right reply is to say what was searched and that nothing was found, not to answer from memory.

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
