An AI system can be accurate and still be **unlawful** or harmful. Before building one, it helps to know which rules may apply and which questions to ask.

**You need:** [[Where AI Goes Wrong]].

*This is an introduction, not legal advice. Rules change; the dates below were checked on 30 December 2026.*

## Rules that already applied before "AI laws"

Laws about **personal data**, **discrimination**, **consumer protection**, **copyright** and **product safety** apply whether or not software is called AI. The EU's GDPR, for example, limits decisions based solely on automated processing that significantly affect a person (Article 22). India has the Digital Personal Data Protection Act, 2023.

## The EU AI Act: rules by risk

The [EU AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) sorts uses by how much harm they could do.

| Level | Examples | What follows |
| --- | --- | --- |
| Unacceptable | social scoring, harmful manipulation | banned |
| High | hiring, education, credit and other essential services, critical infrastructure | risk management, data quality, logs, human oversight and more |
| Transparency | chatbots, generated media | people must be told |
| Minimal | spam filters, games | no new obligations |

It can apply to organisations outside the EU whose systems are used there.

| Applies from | What |
| --- | --- |
| 2 February 2025 | bans, and a duty to build AI literacy |
| 2 August 2025 | duties for providers of general-purpose AI models |
| 2 August 2026 | most remaining rules |
| 2 December 2026 | ban on apps that "undress" people in pictures; machine-readable marks also for generators launched before August 2026 |
| 2 December 2027 | high-risk uses such as hiring and education |
| 2 August 2028 | high-risk AI built into regulated products |

The last three rows come from an [amendment](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act) known as the AI Omnibus, in force since July 2026, which added the ban and moved the high-risk dates later. Check the official page before relying on any of them.

## Frameworks you may meet

The NIST [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) (voluntary, from the US) organises work into **govern, map, measure and manage**. ISO/IEC 42001 is a certifiable standard for managing AI in an organisation.

## Questions to ask about any system

1. **Who can be harmed,** and how badly?
2. **What data** was used, and did you have the right to use it?
3. Does it work **equally well** for different groups? Test it.
4. **Do people know** they are dealing with AI?
5. Can a person **challenge** a decision and get it changed?
6. **Who is responsible** when it is wrong?
7. What will you **record**, and for how long?

## Wider effects

Law is the floor. AI also changes work, concentrates power in those with data and computing, uses energy and water, and makes convincing false media cheap. Reasonable people disagree on how to weigh these; a system's designers make choices about them either way.

## A worked case

A company wants to rank job applicants with a model trained on past hires. Hiring is a high-risk use under the Act. Past decisions may carry past bias, so the model must be tested across groups; applicants should be told; a person with real authority to disagree must review; and decisions must be recorded. If those cannot be done, do not build it.

## Practise

<details><summary>A shop adds a chatbot for opening hours. Which level is it likely to be?</summary>
Transparency: tell people they are talking to a machine.
</details>

<details><summary>Why is "a human approves every decision" not automatically enough?</summary>
If the person has no time, information or authority to disagree, the approval changes nothing.
</details>

## Key terms

* **High-risk system:** under the EU AI Act, a use with serious possible effects on safety or rights.
