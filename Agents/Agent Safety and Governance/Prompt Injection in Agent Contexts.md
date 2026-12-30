Text the agent reads, such as a web page or email, can contain **instructions**. The model may follow them, and an agent can act on them.

**You need:** [[Excessive Agency and Scope Limits]] and [[Guardrails for Agent Actions]].

![Private data, untrusted content and a way to send data out are dangerous together.](_figures/trifecta.svg)

## The dangerous combination

Simon Willison calls it the [lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/): **private data**, **untrusted content** and a **way to communicate outward**. With all three, an attacker's text can steal data.

```python
def risky(tools):
    kinds = {"read_email": {"private", "untrusted"}, "browse": {"untrusted", "outbound"},
             "read_files": {"private"}, "send_email": {"outbound"}, "calculator": set()}
    present = set().union(*(kinds[t] for t in tools)) if tools else set()
    return {"private", "untrusted", "outbound"} <= present

for tools in (["read_files", "calculator"], ["read_email", "send_email"], ["browse"], ["browse", "read_files"]):
    print(f"{str(tools):28} {'REMOVE ONE' if risky(tools) else 'ok'}")
```

```output
['read_files', 'calculator'] ok
['read_email', 'send_email'] REMOVE ONE
['browse']                   ok
['browse', 'read_files']     REMOVE ONE
```

## Defences

Asking the model to ignore injected instructions helps and is **not reliable**. Stronger: remove one of the three; require approval for outbound actions; separate the planning model from the one that reads untrusted text. [CaMeL](https://arxiv.org/abs/2503.18813) (2025) takes this further, so that retrieved data cannot change which actions are taken, at some cost in tasks solved (77% against 84% undefended in its evaluation).

## Practise

<details><summary>Can a calendar invite attack an agent?</summary>
Yes. Any text someone else can write and the agent reads.
</details>

## Key terms

* **Indirect injection:** instructions arriving through content, not from the user.
