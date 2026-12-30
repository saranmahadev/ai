Instead of one call at a time, the model writes a **short program** that calls tools, loops and filters.

**You need:** [[Designing Tools for Agent Reliability]].

## Why

"Which of these 200 orders are late and over 5,000 rupees?" One call per order means 200 round trips through the model. A program needs one:

```python
orders = [{"id": i, "amount": 1000 + 37 * i % 9000, "days_late": i % 17 - 12} for i in range(200)]
def get_orders():                       # the tool offered to the code
    return orders

generated = """
late = [o for o in get_orders() if o['days_late'] > 0 and o['amount'] > 5000]
print(len(late), 'orders, first ids:', [o['id'] for o in late[:3]])
"""
exec(generated, {"get_orders": get_orders, "print": print, "len": len})
```

```output
20 orders, first ids: [115, 116, 117]
```

Only the **short result** returns to the model, not 200 records.

```bench
id: code-as-tool-interface
title: One program or many calls
fallback: Change the number of items and compare round trips.
```

The approach is studied as [code as actions](https://arxiv.org/abs/2402.01030).

## The danger

`exec` above is **not** a sandbox: restricting names does not stop hostile code. Real systems run generated code in an isolated container with no secrets, limited network, and time and memory limits ([[Sandboxing and Isolation]]).

## Practise

<details><summary>When are single tool calls better?</summary>
When each step needs judgement, or an action needs approval.
</details>

## Key terms

* **Sandbox:** an isolated environment that limits what code can reach.
