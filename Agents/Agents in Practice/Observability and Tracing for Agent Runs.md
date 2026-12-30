Record every model call, tool call and decision, so that a run can be **understood later**.

**You need:** [[Anatomy of an Agent Architecture]].

## A trace is a list of spans

```python
import json
trace = []
def span(kind, name, ms, tokens=0, error=None):
    trace.append({"run": "r-17", "step": len(trace) + 1, "kind": kind, "name": name, "ms": ms, "tokens": tokens, "error": error})

span("model", "plan", 900, 1200)
span("tool", "search_orders", 300, error="timeout")
span("tool", "search_orders", 280)
span("model", "answer", 1100, 2600)

print("total:", sum(s["ms"] for s in trace), "ms,", sum(s["tokens"] for s in trace), "tokens")
print("slowest:", max(trace, key=lambda s: s["ms"])["name"])
print("errors:", [(s["step"], s["name"], s["error"]) for s in trace if s["error"]])
print(json.dumps(trace[1]))
```

```output
total: 2580 ms, 3800 tokens
slowest: answer
errors: [(2, 'search_orders', 'timeout')]
{"run": "r-17", "step": 2, "kind": "tool", "name": "search_orders", "ms": 300, "tokens": 0, "error": "timeout"}
```

```bench
id: observability-tracing
title: Read a trace
fallback: Change how much is logged and see what can still be explained.
```

## What to record

Inputs and outputs of each step, versions of prompts, models and tools, approvals, and the final outcome. Traces contain user data: **redact**, restrict access and set a retention period. [OpenTelemetry](https://opentelemetry.io/) is a common standard for spans.

## Practise

<details><summary>Why record the prompt version?</summary>
To tell whether a change in behaviour came from your change or from something else.
</details>

## Key terms

* **Span:** one timed operation within a trace.
