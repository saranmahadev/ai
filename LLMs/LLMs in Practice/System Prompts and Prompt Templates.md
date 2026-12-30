A **system prompt** sets the model's role and rules before the user says anything. A **template** builds the final text from parts.

**You need:** [[Instruction Dataset Construction]].

## A template

```python
SYSTEM = """You answer questions about our delivery service.
Use only the policy below. If it does not cover the question, say so.
<policy>
{policy}
</policy>"""

def build(policy, question):
    return [{"role": "system", "content": SYSTEM.format(policy=policy)},
            {"role": "user", "content": question}]

for m in build("Refunds within 14 days with a receipt.", "Can I get a refund after a month?"):
    print(f"[{m['role']}]\n{m['content']}")
```

```output
[system]
You answer questions about our delivery service.
Use only the policy below. If it does not cover the question, say so.
<policy>
Refunds within 14 days with a receipt.
</policy>
[user]
Can I get a refund after a month?
```

## Reading the template

The role and rule come first, the policy sits inside markers, and the user's question is separate. The markers help the model tell material to use from instructions to follow. The question in the example asks about a month and the policy says 14 days: a good answer applies the policy and says so. A question about damaged goods is **not covered**, which the instruction tells the model to admit.

## What helps

State the task and audience, give the reason for a rule, show an example of the output, separate data from instructions with clear markers, and say what to do when unsure.

## It is not a lock

Users and documents can sometimes talk a model out of its instructions ([[Adversarial and Jailbreak Evaluation]]), and the prompt can leak. Never put secrets in it; enforce permissions in code.

```bench
id: system-prompt-overhead
title: What the prompt costs
fallback: Change the system prompt's length and see the cost across many requests.
```

## Practise

<details><summary>Why version prompts like code?</summary>
A small wording change can alter behaviour; you need to test it and be able to roll back.
</details>

## Key terms

* **System prompt:** standing instructions given before the conversation.
