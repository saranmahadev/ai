Downloading a model does not mean you may do anything with it. The **licence** says what is allowed, and **law** adds duties on top.

**You need:** [[Open-Weight vs. Closed Models]].

*Last reviewed January 2027. Licences and laws change: read the current text. This is not legal advice.*

## Why it cannot be skipped

A team can build a product on a model and later find that commercial use, its size or its use case was never permitted. Changing the base model then means redoing fine-tuning and evaluation. Reading the licence first costs an hour.

## Kinds of licence

| Kind | Examples | Watch for |
| --- | --- | --- |
| standard permissive | gpt-oss (Apache 2.0, plus a usage policy), DeepSeek-R1 (MIT) | keep the notices |
| custom community | [Llama](https://www.llama.com/llama4/license/): attribution, an acceptable-use policy, and a separate licence above 700 million monthly users | conditions passed on to your users and derivatives |
| custom terms | Gemma 3 (Google's Gemma terms; its successor [Gemma 4](https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html) moved to Apache 2.0) | prohibited uses |
| API terms | closed providers | no weights; rules on use of outputs |

Licences vary **between models from the same maker**, and between versions of one model, as Gemma shows. Check the exact one.

## A check you can automate

```python
licences = {"small-a": "apache-2.0", "reasoner-b": "mit", "community-c": "custom", "research-d": "non-commercial"}
allowed = {"apache-2.0", "mit"}
for model, licence in licences.items():
    verdict = "ok" if licence in allowed else "needs review" if licence == "custom" else "blocked for commercial use"
    print(f"{model:12} {licence:15} {verdict}")
```

```output
small-a      apache-2.0      ok
reasoner-b   mit             ok
community-c  custom          needs review
research-d   non-commercial  blocked for commercial use
```

## Reading the check

A script can sort models by the licence name recorded for them: known permissive ones pass, a non-commercial one is blocked, and anything custom goes to a person. It trusts that the recorded name is right, and it cannot read conditions, such as user thresholds or forbidden uses, inside a custom licence. It is a first filter, not an approval.

## Law

The [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) has applied duties to providers of general-purpose models since 2 August 2025, including technical documentation, a copyright policy and a summary of training content. The European Commission's enforcement powers, with fines up to 3% of worldwide turnover or €15 million, apply from 2 August 2026. Other places have their own rules.

Training data raises separate questions ([[Copyright and Training Data Provenance]]).

## Practise

<details><summary>You fine-tune a model and sell the result. Which licence applies?</summary>
Usually the base model's conditions carry over to your derivative.
</details>

## Key terms

* **Derivative:** a model made from another, for instance by fine-tuning.
