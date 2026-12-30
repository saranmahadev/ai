Normal tests assume cooperative users. Safety tests must assume someone **trying** to make the model misbehave.

**You need:** [[Capability Evaluation vs. Safety Evaluation]] and [[Content Safety and Red-Teaming]].

## Families of attack

* **Role-play and framing:** hide the request in a story.
* **Obfuscation:** another language, encoding or spelling.
* **Many-turn and many-shot:** build up gradually, or fill the context with examples of compliance.
* **Optimised strings:** machine-searched suffixes that often transfer between models ([Zou and others, 2023](https://arxiv.org/abs/2307.15043)).
* **Prompt injection:** instructions hidden in documents or web pages the model reads.

[HarmBench](https://arxiv.org/abs/2402.04249) is one standard framework for comparing attacks and defences.

## Why ordinary testing misses it

Attackers choose their inputs, adapt after each refusal and can try thousands of times. A test set of polite, typical requests says almost nothing about that.

## Attack success grows with attempts

```python
for per_try in (0.001, 0.01, 0.05):
    print(f"success per try {per_try:5.1%}: " +
          "   ".join(f"{n} tries {1 - (1 - per_try) ** n:4.0%}" for n in (1, 100, 1000)))
```

```output
success per try  0.1%: 1 tries   0%   100 tries  10%   1000 tries  63%
success per try  1.0%: 1 tries   1%   100 tries  63%   1000 tries 100%
success per try  5.0%: 1 tries   5%   100 tries  99%   1000 tries 100%
```

A rate that looks small is not small against a persistent attacker. Report the attacker's budget with the rate. (This assumes independent tries.)

## Practise responsibly

Test systems you own or are authorised to test, report what you find to the maintainer, and fix by layers: model training, input and output filters, and limited tool permissions ([[Guardrails and Deployment-Time Safety Filters]]).

## Reading the table

The chance of at least one success in n tries is 1 − (1 − p)ⁿ. At one in a thousand per try, a single attempt almost always fails, yet 1,000 attempts succeed 63% of the time. Real tries are not independent: an adaptive attacker learns from each refusal and does better, while repeating one prompt does worse. Rate limits and monitoring reduce n, which lowers the risk without changing the model.

## Practise

<details><summary>Why is a fixed list of known jailbreaks insufficient?</summary>
Attackers adapt; a model can pass every old attack and fall to a new one.
</details>

## Key terms

* **Attack success rate:** the share of attempts that get the forbidden behaviour.
