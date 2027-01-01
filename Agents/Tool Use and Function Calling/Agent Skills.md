A tool lets an agent **do** something. A **skill** teaches it **how** something is done here: a folder of instructions, and sometimes scripts, that the agent opens only when a task calls for it.

**You need:** [[Model Context Protocol and the Tool Ecosystem]] and [[Tool Selection Among Many Candidates]].

*Last reviewed January 2027.*

## The problem

Every team has ways of working that no model was trained on: how invoices are checked, which template a report uses, what to do when the numbers disagree. You can put all that in the system prompt. Then every request, including "what time is it in Tokyo?", carries fifty pages of instructions, which cost tokens and compete for the model's attention.

## Read the label first, the book later

A skill is a directory with a file called `SKILL.md`. At the top is a name and a description; below are the instructions. Further files can sit beside it.

```text
invoice-check/
├── SKILL.md            name, description, then the instructions
├── scripts/totals.py   code the agent can run
└── references/tax.md   details needed only sometimes
```

The agent loads it in stages, which the [specification](https://agentskills.io/specification) calls **progressive disclosure**:

1. At the start it sees only the **name and description** of every skill.
2. When a task matches, it reads that skill's **instructions**.
3. If the instructions point to a reference or a script, it opens that too.

What that saves:

```python
skills, label, body, reference = 40, 60, 2000, 5000        # tokens, typical sizes
everything = skills * (label + body + reference)
staged = skills * label + body + reference                 # one skill used in full
print(f"all skills in the prompt: {everything:,} tokens")
print(f"labels, then one skill:     {staged:,} tokens")
print(f"a request using no skill:   {skills * label:,} tokens")
```

```output
all skills in the prompt: 282,400 tokens
labels, then one skill:     9,400 tokens
a request using no skill:   2,400 tokens
```

Forty skills in full would overflow many models' context. In stages they cost a few thousand tokens.

## The description is the switch

The agent decides from the description alone. So it must say what the skill does **and when to use it**, in the words people actually use:

* Weak: `Helps with invoices.`
* Strong: `Checks supplier invoices against purchase orders and flags differences. Use when the user mentions an invoice, a bill, or a supplier payment.`

If a skill is not being used, the description is almost always the reason. This is the same lesson as with tools: what the model cannot tell apart, it cannot choose ([[Designing Tools for Agent Reliability]]).

## Skill, tool or prompt?

| Put it in | When |
| --- | --- |
| the system prompt | it applies to every request |
| a skill | it is know-how for one kind of task |
| a tool | it needs access to a system, or must run the same way every time |

They combine. A skill often says which tools to use and in what order, and hands exact steps, such as adding up totals, to a script, because a script does not make arithmetic slips.

## Where it goes wrong

* **A skill is code and instructions from someone else.** Installing one from a stranger gives their text a place in your agent's context and their scripts a place on your machine. Read it first ([[Poisoned Tools]]).
* **Too many similar skills.** Two that both mention "reports" compete, and the agent picks either.
* **Out-of-date know-how.** The process changed and the skill did not, and the agent follows the old one with confidence. Give each skill an owner.

## Practise

<details><summary>Why not simply give the agent all the instructions at once?</summary>
They would cost tokens on every request and make it harder for the model to find the part that matters now.
</details>

<details><summary>"Always answer in British English." Skill or system prompt?</summary>
System prompt. It applies to everything, so there is no moment at which to load it.
</details>

## Key terms

* **Skill:** a folder of task-specific instructions an agent loads when needed.
* **Progressive disclosure:** showing a short label first and details only on demand.
