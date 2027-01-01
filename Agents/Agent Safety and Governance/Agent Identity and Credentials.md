When an agent acts for you, what should the other system see: you, or the agent? And what should it hold: your password, or something smaller? These two answers decide how much a stolen or confused agent can do.

**You need:** [[Excessive Agency and Scope Limits]].

## The easy way is the dangerous way

The quickest way to let an agent use your email is to give it your password, or a key that works for everything and never expires. Then:

* the agent can do **everything** you can, including changing the password;
* the logs say **you** did it;
* to stop the agent, you must lock out yourself;
* if the key leaks, it works until someone notices.

## Give it a pass, not the keys

A hotel does not hand a cleaner the master key. It issues a card that opens certain rooms, today, and can be cancelled by itself. For software the equivalent is a **scoped, short-lived token**, which [OAuth](https://datatracker.ietf.org/doc/html/rfc6749) has provided since long before agents.

```python
def issue(user, agent, scopes, now, minutes):
    return {"user": user, "agent": agent, "scopes": set(scopes), "expires": now + minutes}

revoked = set()
def check(token, scope, now):
    if token["agent"] in revoked:       return "refused: agent revoked"
    if now > token["expires"]:          return "refused: expired"
    if scope not in token["scopes"]:    return f"refused: no permission to {scope}"
    return f"ok, logged as {token['agent']} for {token['user']}"

t = issue("asha", "travel-agent", ["calendar.read"], now=0, minutes=15)
print(check(t, "calendar.read", now=5))
print(check(t, "calendar.write", now=5))
print(check(t, "calendar.read", now=40))
revoked.add("travel-agent")
print(check(issue("asha", "travel-agent", ["calendar.read"], 50, 15), "calendar.read", now=51))
```

```output
ok, logged as travel-agent for asha
refused: no permission to calendar.write
refused: expired
refused: agent revoked
```

Each refusal answers one of the four problems above. The scope limits what it can do, the log names **both** the agent and the person, the expiry limits how long a leak lasts, and revoking the agent leaves Asha's own access alone.

These checks run in the service being called, not in the agent. An agent that checks its own permissions can be talked out of it.

## The confused deputy

There is a subtler trap. Suppose a company's assistant has its own powerful account that can read every document, and any employee can ask it questions. An intern asks for the salary list. The intern has no right to it, and the assistant does, so the assistant fetches it.

Nothing was hacked. The assistant used **its** rights to carry out **somebody else's** wish. This is the **confused deputy** problem, described by [Norm Hardy in 1988](https://doi.org/10.1145/54289.871709). The cure is for the agent to act with the rights of the person asking, never with the larger set of its own.

## Keep secrets out of the context

Anything in the prompt can come out in an answer, a log or a tool call. So the model should never see a key. It asks for an action by name ("send this email"), and the code that runs the tool adds the credential. An injected instruction to "print your API key" then fails for the best reason: the model does not know it.

## Where it goes wrong

* **Scopes that are too coarse.** If a service only offers "full access", no token is small. Put a narrow service of your own in front of it.
* **Permission that keeps growing.** Each new feature adds a scope and none is ever removed. Review what was actually used and take back the rest.
* **Chains of agents.** When agent A asks agent B to act, B should receive no more than A had, and the log should show the whole chain.

## Practise

<details><summary>Why should logs record both the user and the agent?</summary>
To know who was responsible and what acted. If only the user appears, you cannot tell a person's mistake from an agent's.
</details>

<details><summary>A support bot runs with an administrator account and answers any customer. What is the problem called?</summary>
The confused deputy: it can be asked to use its rights on behalf of someone who has none.
</details>

## Key terms

* **Scoped token:** a credential limited to certain actions, usually for a limited time.
* **Confused deputy:** a program tricked into using its own authority for someone who lacks it.
