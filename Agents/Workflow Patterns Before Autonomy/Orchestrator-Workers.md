One call **plans the subtasks at run time**, workers do them, and the results are combined.

**You need:** [[Parallelization: Sectioning and Voting]].

![An orchestrator splits a task, workers run, and the results are synthesised.](_figures/orchestrator.svg)

## When it earns its cost

Use it when you cannot list the parts in advance: which files a change touches, which sources a question needs. The orchestrator reads the request, decides the parts, writes a brief for each and merges the answers. If the parts are the same every time, plain sectioning is cheaper and easier to test.

## The difference from sectioning

The pieces are not known in advance:

```python
CODE = {"auth.py": "def login(user): ...", "billing.py": "def charge(amount): ...", "ui.py": "def render(): ..."}

def orchestrate(request):                                    # scripted: a model would choose
    return [f for f in CODE if any(word in CODE[f] for word in request)]

def worker(file, task):
    return f"{file}: add input validation to {CODE[file].split('(')[0][4:]}()"

for request in (("login", "charge"), ("render",)):
    files = orchestrate(request)
    print("workers:", len(files), [worker(f, request) for f in files])
```

```output
workers: 2 ['auth.py: add input validation to login()', 'billing.py: add input validation to charge()']
workers: 1 ['ui.py: add input validation to render()']
```

## Reading the run

The same code produced two workers for one request and one for the other: the number came from the request. The scripted orchestrator matches words; a real one would reason about the code, and could miss a file or invent one. Check its plan against what exists before starting workers.

Merging is where quality is often lost. Workers that edit the same function, or make different assumptions, produce pieces that do not fit. Give them the shared constraints up front, and have the synthesis step check for conflicts, not merely concatenate.

## Costs

Calls grow with the number of subtasks, plus planning and synthesis. A bad plan wastes all of them, so log the plan and cap the number of workers. Source: [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

## Practise

<details><summary>What must each worker be given?</summary>
A self-contained description: it does not see the orchestrator's context unless you pass it.
</details>

## Key terms

* **Synthesis:** combining the workers' outputs into one result.
