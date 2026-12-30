A working agent is about thirty lines: tools, a model that picks one, and a loop that runs it.

**You need:** [[Anatomy of an Agent Architecture]].

## The four pieces

Read the program in this order.

* **Tools** are ordinary functions. `calculate` walks the parsed expression and accepts only numbers and four operators. Calling Python's `eval` on model output instead would let it run any code.
* **The model** is a function from the goal and history to the next action. Everything it "knows" about the task comes through `history`.
* **The loop** runs the action, records the result and asks again.
* **The limit**, `max_steps`, guarantees that it ends.

## The whole program

The model is scripted so the run is repeatable; everything else is what a real agent does.

```python
import ast, operator

files = {"sales.csv": "north,120\nsouth,95\neast,143", "notes.txt": "targets are in goals.txt", "goals.txt": "total target,400"}

def read_file(name):
    return files.get(name, f"error: no file called {name}. Files: {sorted(files)}")

def calculate(expression):
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
    def walk(n):
        return n.value if isinstance(n, ast.Constant) else ops[type(n.op)](walk(n.left), walk(n.right))
    return str(walk(ast.parse(expression, mode="eval").body))

TOOLS = {"read_file": read_file, "calculate": calculate}

def model(goal, history):
    """A scripted stand-in for a language model: it chooses the next action from what it has seen."""
    if not history:
        return ("read_file", "sales.csv")
    last = history[-1][2]
    if len(history) == 1:
        return ("calculate", " + ".join(line.split(",")[1] for line in last.split("\n")))
    if len(history) == 2:
        return ("read_file", "target.txt")                  # a wrong guess
    if last.startswith("error"):
        return ("read_file", "goals.txt")                   # corrected using the error message
    total, target = history[1][2], last.split(",")[1]
    return ("finish", f"Sales were {total} against a target of {target}: {'met' if int(total) >= int(target) else 'missed'}.")

def run(goal, max_steps=8):
    history = []
    for step in range(1, max_steps + 1):
        tool, argument = model(goal, history)
        if tool == "finish":
            return argument
        result = TOOLS[tool](argument) if tool in TOOLS else f"error: no tool {tool}"
        print(f"{step}. {tool}({argument!r}) → {result.splitlines()[0][:60]}")
        history.append((tool, argument, result))
    return "stopped: step limit reached"

print(run("Did we meet the sales target?"))
```

```output
1. read_file('sales.csv') → north,120
2. calculate('120 + 95 + 143') → 358
3. read_file('target.txt') → error: no file called target.txt. Files: ['goals.txt', 'note
4. read_file('goals.txt') → total target,400
Sales were 358 against a target of 400: missed.
```

Read step 3: it guessed a file name wrongly. Because the **error message listed the real files**, the next step recovered. Good error messages are part of an agent's design.

## Follow the history

After step 1 the history holds the three sales lines; step 2 turns them into a sum, 358. Step 3 asks for `target.txt`, which does not exist. The loop does not crash: the error string becomes just another observation. Step 4 uses it to read the right file, and the final answer compares 358 with 400.

Notice what the scripted model cannot do: cope with anything its author did not foresee. A real model handles new situations, and for the same reason it may pick wrong tools, misread results or stop early. The loop, the limits and the error messages are what keep those mistakes recoverable.

## Swap in a real model

```python no-run
import anthropic
client = anthropic.Anthropic()
schemas = [{"name": "read_file", "description": "Read a file by name.",
            "input_schema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}},
           {"name": "calculate", "description": "Evaluate arithmetic such as '2 + 3 * 4'.",
            "input_schema": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]}}]
messages = [{"role": "user", "content": "Did we meet the sales target?"}]
for _ in range(8):                                                    # the loop, with its limit
    reply = client.messages.create(model="<a current model id>", max_tokens=1000, tools=schemas, messages=messages)
    messages.append({"role": "assistant", "content": reply.content})
    calls = [b for b in reply.content if b.type == "tool_use"]
    if not calls:
        break
    messages.append({"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": c.id, "content": TOOLS[c.name](**c.input)} for c in calls]})
```

## Exercises

1. Add a `list_files` tool.
2. Make the step limit 3 and see what the user is told.
3. Add a `write_file` tool that asks for confirmation first.

## Practise

<details><summary>Why return errors as text instead of crashing?</summary>
So the model can read what went wrong and try something else.
</details>

## Key terms

* **Tool schema:** the name, description and parameters a model is told about.
