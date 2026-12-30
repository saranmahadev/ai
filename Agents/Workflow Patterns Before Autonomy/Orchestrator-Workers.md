One call **plans the subtasks at run time**, workers do them, and the results are combined.

**You need:** [[Parallelization: Sectioning and Voting]].

![An orchestrator splits a task, workers run, and the results are synthesised.](_figures/orchestrator.svg)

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
    print(f"{len(files)} workers:", [worker(f, request) for f in files])
```

```output
2 workers: ['auth.py: add input validation to login()', 'billing.py: add input validation to charge()']
1 workers: ['ui.py: add input validation to render()']
```

## Costs

Calls grow with the number of subtasks, plus planning and synthesis. A bad plan wastes all of them, so log the plan and cap the number of workers. Source: [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

## Practise

<details><summary>What must each worker be given?</summary>
A self-contained description: it does not see the orchestrator's context unless you pass it.
</details>

## Key terms

* **Synthesis:** combining the workers' outputs into one result.
