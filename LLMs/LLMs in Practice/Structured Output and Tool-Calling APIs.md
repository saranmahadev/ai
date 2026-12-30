Programs need data in a fixed shape, not prose. Ask for JSON that matches a **schema**, and check it.

**You need:** [[Constrained and Structured Generation]].

## Why check at all

A reply that is almost JSON, with a sentence before it or a number written as text, breaks the program that reads it. The check turns an unpredictable string into either a valid object or a known failure.

## Validate and retry

```python
import json
schema = {"city": str, "nights": int}

def validate(text):
    data = json.loads(text)
    for key, kind in schema.items():
        if not isinstance(data.get(key), kind):
            raise ValueError(f"'{key}' must be {kind.__name__}")
    return data

replies = iter(['Sure! {"city": "Goa"}', '{"city": "Goa", "nights": "three"}', '{"city": "Goa", "nights": 3}'])
for attempt in range(1, 4):
    try:
        print("accepted:", validate(next(replies)))
        break
    except ValueError as error:
        print(f"attempt {attempt} rejected: {error}")
```

```output
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: 'nights' must be int
accepted: {'city': 'Goa', 'nights': 3}
```

(The replies are scripted.) Feed the error back to the model on retry.

## Guaranteed shape

Many APIs and libraries can **constrain** decoding so output must match a schema ([[Constrained and Structured Generation]]). That guarantees the form, **not** that the values are true.

## Reading the three attempts

The first reply was not JSON. The second had the right shape with a number as a string. The third passed. Limit the retries and decide what happens after the last one. A valid object can still say the wrong city, so check values against what you know where it matters.

## Tool calls

A tool call is structured output naming a function and its arguments. Your code runs it; check arguments and permissions first ([[Tool-Augmented Reasoning (ReAct-Style)]]).

```bench
id: structured-output-success
title: Retries and success
fallback: Change the chance of valid output and the retry limit.
```

## Practise

<details><summary>Output is valid JSON but the date is wrong. What catches that?</summary>
Checks on values: ranges, lookups against your data, or human review.
</details>

## Key terms

* **Schema:** a description of the required fields and types.
