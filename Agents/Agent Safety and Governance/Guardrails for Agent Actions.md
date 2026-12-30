Checks that run **between** the model's request and the real action.

**You need:** [[Guardrails and Deployment-Time Safety Filters]] and [[Tool Result Verification]].

## Why a gate

It is one place, outside the model, where every action can be inspected, limited, logged and refused. It does not depend on the model understanding or obeying the rule.

## A gate every call passes

```python
spent = []
def gate(tool, args):
    if tool not in {"read_orders", "refund"}:
        return "blocked: tool not allowed"
    if tool == "refund":
        if args["amount"] <= 0 or args["amount"] > args["order_total"]:
            return "blocked: amount outside the order"
        if sum(spent) + args["amount"] > 2000:
            return "held: daily refund limit, ask a person"
        spent.append(args["amount"])
    return "allowed"

for call in (("refund", {"amount": 800, "order_total": 900}), ("refund", {"amount": 9000, "order_total": 900}),
             ("refund", {"amount": 900, "order_total": 900}), ("refund", {"amount": 500, "order_total": 600}),
             ("drop_table", {})):
    print(call[0], call[1].get("amount", ""), "→", gate(*call))
```

```output
refund 800 → allowed
refund 9000 → blocked: amount outside the order
refund 900 → allowed
refund 500 → held: daily refund limit, ask a person
drop_table  → blocked: tool not allowed
```

Note the **cumulative** limit: each refund was reasonable, the total was not.

## Reading the calls

800 of a 900 order is fine. 9,000 exceeds the order and is blocked. The next 900 passes, bringing the day's total to 1,700; the following 500 would reach 2,200, so it is held. An unlisted tool never runs.

Look at what the gate trusts: it takes `order_total` from the model's arguments. An attacker who can steer the model can lie about it. A real gate must **look up** the order itself, and also check that this user owns it and that it has not already been refunded.

## Layers

Input filters, this action gate, output checks, rate limits and a **stop switch**. Deterministic rules are dependable; model-based filters catch more and can be fooled.

## Practise

<details><summary>What should a blocked call return to the agent?</summary>
A clear reason, so it can stop or ask a person, not try to get round it blindly.
</details>

## Key terms

* **Guardrail:** an enforced check on behaviour.
