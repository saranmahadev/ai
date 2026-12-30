You have written the agent loop by hand. A **framework** supplies the parts that are tedious to write well: saving state, pausing for a person, resuming after a crash and tracing what happened. This lesson rebuilds a small agent with one, [LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts).

**You need:** [[Build an Agent from Scratch]].

## The idea: a graph over shared state

You describe the agent as **nodes** (functions that read the state and return changes) joined by **edges** (what runs next). An edge can depend on the state, which is how the loop is written.

![The model node chooses an action. If it needs a tool, the tool node runs and returns to the model; otherwise the graph ends.](_figures/agent-graph.svg)

## The agent

The "model" is a few lines of rules, so the example runs without an API key. Swapping in a real model changes only that function.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    question: str
    notes: list
    answer: str

PRICES = {"apple": 30, "mango": 80}

def model(state):                         # stands in for a language model
    if not state["notes"]:
        item = next(w for w in state["question"].split() if w in PRICES)
        return {"answer": "", "notes": [("need", item)]}
    item, price = state["notes"][-1]
    return {"answer": f"Three {item}s cost {3 * price}."}

def tool(state):
    _, item = state["notes"][-1]
    return {"notes": [(item, PRICES[item])]}

def route(state):
    return END if state["answer"] else "tool"

builder = StateGraph(State)
builder.add_node("model", model)
builder.add_node("tool", tool)
builder.add_edge(START, "model")
builder.add_conditional_edges("model", route)
builder.add_edge("tool", "model")
app = builder.compile()

start = {"question": "What do three mango cost ?", "notes": [], "answer": ""}
for step in app.stream(start, {"recursion_limit": 10}):
    print(step)
```

```output
{'model': {'answer': '', 'notes': [('need', 'mango')]}}
{'tool': {'notes': [('mango', 80)]}}
{'model': {'answer': 'Three mangos cost 240.'}}
```

## Reading the stream

Each line is one node and what it changed: the model asked for a price, the tool supplied it, the model answered. `recursion_limit` stops a model that keeps asking for ever, the same guard you wrote by hand.

## What the framework gives you: pause and resume

Add a **checkpointer**, which saves the state after every step, and a node may stop and wait for a person.

```python
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

class Refund(TypedDict):
    amount: int
    result: str

def refund(state):
    approved = interrupt({"question": "Refund this amount?", "amount": state["amount"]})
    return {"result": f"refunded {state['amount']}" if approved else "refused"}

builder = StateGraph(Refund)
builder.add_node("refund", refund)
builder.add_edge(START, "refund")
builder.add_edge("refund", END)
app = builder.compile(checkpointer=InMemorySaver())

config = {"configurable": {"thread_id": "order-7"}}
paused = app.invoke({"amount": 9000, "result": ""}, config)
print(paused["__interrupt__"][0].value)
print(app.invoke(Command(resume=False), config)["result"])
```

```output
{'question': 'Refund this amount?', 'amount': 9000}
refused
```

The first call returned at `interrupt` with the question. The second, with the **same thread id**, loaded the saved state and continued, and `resume=False` became the value of `interrupt`. An in-memory saver is for trying things out; a real service needs one backed by a database, or a restart loses every waiting run.

## A trap worth knowing

On resume, the node that paused **runs again from its first line**. Anything before `interrupt` happens twice. Put side effects after it, or make them safe to repeat ([[Long-Running Agents]]).

## Do you need a framework?

| | By hand | With a framework |
| --- | --- | --- |
| a loop with a few tools | a page of clear code | more to learn than to save |
| saving, pausing, resuming | real work to get right | provided |
| debugging | you see every line | layers between you and the prompt |
| upgrades | yours to manage | interfaces change |

Anthropic's advice in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) is to start with direct model calls and add a framework only when you understand what it does underneath. That is why this lesson comes second.

## Practise

<details><summary>What does the checkpointer make possible?</summary>
Stopping a run and continuing it later from the saved state, after a person replies or after a crash.
</details>

<details><summary>A node sends an email and then calls interrupt. What happens on resume?</summary>
The node runs again from the start, so the email is sent a second time.
</details>

## Key terms

* **Checkpointer:** the part that saves a graph's state after each step.
