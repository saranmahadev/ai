A tool returning something is not the same as the task being done. **Check** before building on it.

**You need:** [[Prompt Chaining]].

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

## Practise

<details><summary>What is worth verifying most carefully?</summary>
Actions that cost money, change data or cannot be undone.
</details>

## Key terms

* **Read-back:** confirming a change by reading the result.
