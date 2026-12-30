Some things should not be worked out in the head. A model can **reason, call a tool, read the result, and continue**.

**You need:** [[Chain-of-Thought Prompting]] and [[Code Generation and Program Synthesis]].

![Thought, then an action calling a tool, then the observation, repeated until an answer.](_figures/react.svg)

## Why interleave

Reasoning first and acting afterwards means planning without the facts. Acting without reasoning means not knowing what to look for next. Alternating lets each observation shape the following thought.

## The loop

The model's part is scripted here; the loop and the tools are real:

```python
import ast, operator
OPS = {ast.Mult: operator.mul, ast.Add: operator.add, ast.Sub: operator.sub, ast.Div: operator.truediv}

def calculate(expression):
    def walk(node):
        if isinstance(node, ast.Constant):
            return node.value
        return OPS[type(node.op)](walk(node.left), walk(node.right))
    return walk(ast.parse(expression, mode="eval").body)

FACTS = {"population of iceland": 390_000, "coffee kg per person iceland": 9}      # illustrative values
TOOLS = {"lookup": FACTS.get, "calculate": calculate}

def scripted_model(history):
    seen = [line for line in history if line.startswith("Observation")]
    if len(seen) == 0:
        return ("lookup", "population of iceland")
    if len(seen) == 1:
        return ("lookup", "coffee kg per person iceland")
    if len(seen) == 2:
        a, b = (s.split(": ")[1] for s in seen)
        return ("calculate", f"{a} * {b} / 1000")
    return ("answer", seen[-1].split(": ")[1] + " tonnes")

history = []
while True:
    action, argument = scripted_model(history)
    print(f"{action}({argument!r})")
    if action == "answer":
        break
    history.append(f"Observation: {TOOLS[action](argument)}")
```

```output
lookup('population of iceland')
lookup('coffee kg per person iceland')
calculate('390000 * 9 / 1000')
answer('3510.0 tonnes')
```

```bench
id: react-tool-call
title: Think, act, observe
fallback: Step through reasoning that calls tools and uses their results.
```

The pattern is from [ReAct](https://arxiv.org/abs/2210.03629). [[Agents]] builds on it.

## Reading the trace

Two lookups fetch a population and a consumption figure, the calculator combines them, and only then comes the answer: 390,000 people × 9 kg is 3,510 tonnes. Every number in the answer can be traced to an observation. The result is only as good as those figures: the model should say where they came from and how old they are.

## Care

Tool output is **data, not instructions**: a web page can contain text that tries to steer the model. Restrict what tools may do, and confirm actions that change things. The parser above refuses anything but arithmetic, rather than calling `eval`.

## Practise

<details><summary>Why cap the number of loop turns?</summary>
A confused model can call tools forever.
</details>

## Key terms

* **Observation:** the result a tool returns into the context.
