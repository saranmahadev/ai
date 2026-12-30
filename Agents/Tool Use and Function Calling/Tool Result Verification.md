A tool returning something is not the same as the task being done. **Check** before building on it.

**You need:** [[Prompt Chaining]].

## Why a result can mislead

A model tends to treat whatever comes back as true. But services return stale data, partial lists, empty results for a misspelt query and error pages marked as success. If the agent builds on a bad result, every later step inherits the mistake, and the final answer gives no hint where it went wrong.

## Check shape and sense

```python
def verify(result):
    if not isinstance(result, dict) or "temperature_c" not in result:
        return "wrong shape"
    if not -90 <= result["temperature_c"] <= 60:
        return "implausible value"
    return "accept"

for result in ({"temperature_c": 31}, {"temperature_c": 310}, {"error": "city not found"}, "<html>Sign in</html>"):
    print(f"{verify(result):17} {result}")
```

```output
accept            {'temperature_c': 31}
implausible value {'temperature_c': 310}
wrong shape       {'error': 'city not found'}
wrong shape       <html>Sign in</html>
```

The last is common: a login page returned with a success status.

## Check the effect

After writing, **read back**; after editing code, run it; after sending, confirm the record exists. This checks the world instead of the tool's word.

```python
disk = {}
def write_file(name, text): return "success"              # a faulty tool: reports success, writes nothing
print("tool says:", write_file("report.txt", "done"))
print("read back:", disk.get("report.txt", "MISSING"))
```

```output
tool says: success
read back: MISSING
```

Results are also **untrusted input**: text in them may try to instruct the agent ([[Security and Data Leakage in RAG]]).

## How much to check

Match the effort to the harm. A shape and range check costs nothing and belongs on every result. Reading back after a write costs one call and is worth it for anything that matters. Asking a second source, or a person, is for actions that are expensive or permanent. A range check also has limits: 31 °C passes even if it is yesterday's reading, or for the wrong city. Where it matters, have the tool return **what it answered about** (city, time) and compare that with what was asked.

## Practise

<details><summary>What is worth verifying most carefully?</summary>
Actions that cost money, change data or cannot be undone.
</details>

## Key terms

* **Read-back:** confirming a change by reading the result.
