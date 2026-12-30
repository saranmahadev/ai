When one team's agent needs help from another team's agent, they need a shared way to say what each can do, hand over a piece of work and follow it to the end. An **agent-to-agent protocol** is that shared way.

**You need:** [[Model Context Protocol and the Tool Ecosystem]] and [[Supervisor-Orchestrator Patterns]].

## Why a tool call is not enough

Inside one program, an orchestrator just calls a function. Across companies it cannot: the other agent runs somewhere else, keeps its own memory and tools, and will not show them. Its work may also take minutes, need a question answered halfway, or need your permission for a step. A tool call that returns once has no room for any of that.

So the unit of work becomes a **task** with a lifecycle, not a function result. The protocol described here is [A2A (Agent2Agent)](https://a2a-protocol.org), an open standard under the Linux Foundation, at version 1.0 when this was written.

| | [[Model Context Protocol and the Tool Ecosystem|MCP]] | A2A |
| --- | --- | --- |
| Connects | an application to tools and data | an agent to another agent |
| The other side | does what it is called to do | decides for itself how to do it |
| Unit of work | a tool call and its result | a task that can pause and resume |

The two combine: an agent reached over A2A may use MCP for its own tools.

## Finding out what an agent can do

Each agent publishes an **Agent Card**, a JSON description, conventionally at `/.well-known/agent-card.json`. The caller reads it and decides whether to use this agent at all.

```python
import json

CARD = {"name": "Travel Agent", "version": "1.0.0",
        "description": "Plans and books business travel.",
        "supportedInterfaces": [{"url": "https://travel.example.com/a2a", "protocolBinding": "JSONRPC", "protocolVersion": "1.0"}],
        "skills": [{"id": "book-flight", "name": "Book a flight", "tags": ["travel", "flight"]},
                   {"id": "book-hotel", "name": "Book a hotel", "tags": ["travel", "hotel"]}]}

def can_help(card, need):
    return [skill["name"] for skill in card["skills"] if need in skill["tags"]]

print(can_help(CARD, "flight"))
print(can_help(CARD, "payroll"))
```

```output
['Book a flight']
[]
```

## A task's life

![A task goes from submitted to working, may pause to ask for input or authorisation, and ends completed, failed, canceled or rejected.](_figures/a2a-task.svg)

The caller sends a message; the other agent replies either with a plain message or with a task. A task moves between states until it reaches a **terminal** one, after which it accepts no more messages. This toy follows those rules. The state names are the specification's.

```python
TERMINAL = {"TASK_STATE_COMPLETED", "TASK_STATE_FAILED", "TASK_STATE_CANCELED", "TASK_STATE_REJECTED"}

class TravelAgent:
    def __init__(self):
        self.tasks = {}

    def send(self, text, task_id=None):
        task = self.tasks.get(task_id) or {"id": f"task-{len(self.tasks) + 1}", "heard": []}
        if task.get("state") in TERMINAL:
            return {"error": "task already finished"}
        self.tasks[task["id"]] = task
        task["heard"].append(text)
        if "from" not in " ".join(task["heard"]):
            task.update(state="TASK_STATE_INPUT_REQUIRED", ask="Where are you flying from?")
        else:
            task.update(state="TASK_STATE_COMPLETED", ask=None, result="Held: Chennai to Delhi, 09:40")
        return {k: task[k] for k in ("id", "state", "ask", "result") if task.get(k)}

agent = TravelAgent()
first = agent.send("Book me a flight to Delhi on Monday")
print(first)
second = agent.send("from Chennai", first["id"])
print(second)
print(agent.send("make it Tuesday", first["id"]))
```

```output
{'id': 'task-1', 'state': 'TASK_STATE_INPUT_REQUIRED', 'ask': 'Where are you flying from?'}
{'id': 'task-1', 'state': 'TASK_STATE_COMPLETED', 'result': 'Held: Chennai to Delhi, 09:40'}
{'error': 'task already finished'}
```

## Reading the exchange

The first message was missing the origin, so the task paused in `TASK_STATE_INPUT_REQUIRED` with a question. The second message named the **same task id**, which is how the agent knew it was an answer rather than a new request. The third arrived after completion and was refused: a finished task stays finished, and a change means a new task.

On the wire, this is ordinary web traffic. In the JSON-RPC binding the request names the method `SendMessage`, and a long task can be followed by polling `GetTask`, by a stream of updates, or by a notification sent back to the caller.

## Where it goes wrong

* **A card is a claim, not proof.** An agent can advertise skills it performs badly, or pretend to be someone else. Know who you are calling, and authenticate them.
* **Replies are untrusted input.** Text from another agent can carry instructions ([[Prompt Injection in Agent Contexts]]). Treat it as data.
* **Permission does not travel by itself.** The protocol has a state for asking for authorisation, but says nothing about what a granted credential may be used for. Your system decides that.
* **Loops.** Two agents can ask each other for clarification for ever. Set a limit on turns and on spending ([[Coordination Failures and Deadlock]]).

## When to use it

Use a protocol when the agents belong to **different owners or different codebases**. Inside one program, a function call or a queue is simpler, faster and easier to debug. And first ask whether you need two agents at all ([[When One Agent Is Better Than Many]]).

## Practise

<details><summary>Why is work modelled as a task rather than a single response?</summary>
It may take a long time, need more input or authorisation partway, and have to be followed, cancelled or resumed.
</details>

<details><summary>An agent's card says it can approve refunds. What should the caller check?</summary>
Who the agent really is, whether it is allowed to approve refunds in your system, and what the approval covers. The card only states a claim.
</details>

## Key terms

* **Agent Card:** a published JSON description of an agent's skills and how to reach it.
* **Task:** a unit of work between agents, with a state that changes until it is terminal.
