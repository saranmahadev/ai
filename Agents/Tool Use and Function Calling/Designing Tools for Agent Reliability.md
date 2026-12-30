A tool's name, description and parameters are the only manual the model has. Design them like an interface for a new colleague.

**You need:** [[Tool Result Verification]].

## What the model has to go on

It cannot read your code or ask a colleague. From the name, description and parameter types alone it must decide whether this is the right tool and what to put in each field. Every ambiguity becomes a guess.

## Two schemas for one job

```json
{"name": "do_order", "description": "Order operations.",
 "input_schema": {"type": "object", "properties": {"data": {"type": "string"}}}}
```

```json
{"name": "cancel_order",
 "description": "Cancel one unshipped order. Fails if it has shipped; use create_return then.",
 "input_schema": {"type": "object", "additionalProperties": false, "required": ["order_id", "reason"],
   "properties": {"order_id": {"type": "string", "description": "Like ORD-10482"},
                  "reason": {"type": "string", "enum": ["changed_mind", "too_slow", "wrong_item"]}}}}
```

The second says what it does, when not to use it, what valid values look like and allows nothing else.

## Validate, and explain failures

```python
import re
def cancel_order(args):
    errors = []
    if not re.fullmatch(r"ORD-\d{5}", args.get("order_id", "")):
        errors.append("order_id must look like ORD-10482")
    if args.get("reason") not in {"changed_mind", "too_slow", "wrong_item"}:
        errors.append("reason must be changed_mind, too_slow or wrong_item")
    return "; ".join(errors) if errors else "cancelled " + args["order_id"]

print(cancel_order({"order_id": "10482", "reason": "late"}))
print(cancel_order({"order_id": "ORD-10482", "reason": "too_slow"}))
```

```output
order_id must look like ORD-10482; reason must be changed_mind, too_slow or wrong_item
cancelled ORD-10482
```

## Reading the errors

The first call gets **both** problems at once, with an example of the right form, so one more attempt can fix everything. A bare "invalid input" would leave the model guessing. Validation also protects the system: a pattern for identifiers and a fixed list of reasons mean that free text written by someone else cannot slip into those fields.

Count the choices you force. One `cancel_order` tool is easier to use than a `manage_order` tool with a mode switch, and both are easier than five tools whose differences are a single word. When a tool is often misused, first change its name or description, then test again with the same requests.

## Guidelines

Few, distinct tools; one job each; short results with what is needed next; safe defaults; separate **read** from **write**. Test tools with the model and read the transcripts: confusion shows up quickly.

## Practise

<details><summary>Why is returning a 5,000-line log a poor design?</summary>
It fills the context and buries the relevant line. Filter or paginate.
</details>

## Key terms

* **Input schema:** the declared types and rules for a tool's arguments.
