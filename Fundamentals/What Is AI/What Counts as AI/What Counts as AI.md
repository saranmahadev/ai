**Artificial intelligence** has no single agreed definition, so whether something "counts" depends on which question you are asking. This topic lays out the main definitions, shows what each one includes and excludes, and settles on a working one.

**You need:** nothing. Start here.

## Why the word is slippery

Is a thermostat AI? A chess program? A calculator? A chatbot? Reasonable people disagree, and usually not because they disagree about the machine. They disagree about the word.

The phrase "artificial intelligence" was introduced in a 1955 [proposal for a summer workshop](http://jmc.stanford.edu/articles/dartmouth/dartmouth.pdf), held at Dartmouth College in 1956. Its authors wanted to study how to make machines use language, form concepts, solve problems "now reserved for humans" and improve themselves. That is a list of ambitions, not a boundary.

The boundary has moved ever since. Once a task is solved and becomes routine, such as reading postal codes or planning a driving route, people tend to stop calling it AI. This is often called the **AI effect**. The word keeps pointing at whatever still seems hard.

## Four families of definition

Russell and Norvig's textbook *Artificial Intelligence: A Modern Approach* sorts definitions with two questions. Is the system judged by what it **thinks** or by what it **does**? Is the standard **human** performance or **rational** performance, meaning the best available choice?

| | Compared with humans | Compared with an ideal of rationality |
| --- | --- | --- |
| **What it does** | Act like a person (the Turing test) | Act to achieve its goal as well as it can |
| **How it thinks** | Think the way people think (cognitive modelling) | Reason by correct rules (logic) |

Each cell leads to a different research programme:

* **Thinking like a human** treats AI as a way to study minds. Success means matching human mistakes as well as human successes.
* **Thinking rationally** goes back to logic. It works well when knowledge can be stated exactly and badly when the world is uncertain.
* **Acting like a human** judges only behaviour, which is testable, but rewards imitation: a machine that pretends to be bad at arithmetic would score higher.
* **Acting rationally** asks whether the system does well by its own goal. Most of modern AI works here, because a goal can usually be written down and measured.

## Why the choice of cell matters

Ask the four families to judge a route planner. It does not think like a person and would fail a conversation, yet it acts to achieve its goal as well as it can. Three cells reject it and one accepts it, so the definition decides the verdict.

## A working definition

This site uses three traits that most definitions reach for:

1. It **takes in information** about its situation.
2. It **chooses** outputs or actions in pursuit of a goal.
3. It **improves from experience**, although not everything called AI does.

| System | Takes in information | Pursues a goal | Learns |
| --- | --- | --- | --- |
| Pocket calculator | Only the sum you type | No | No |
| Thermostat | Temperature | Hold a target | No |
| Route planner using a fixed map | Start and destination | Shortest route | No |
| Spam filter that learns from your reports | Email text | Keep junk out | Yes |

The calculator computes and does not choose. The thermostat and route planner choose but never improve. Under a broad "rational agent" definition they count; in everyday speech many people would say the thermostat does not. The learning spam filter has all three traits, and hardly anyone disputes it.

So when two people argue whether something is "really AI", first ask which traits each requires. The argument is usually about that.

## Questions to test yourself

<details><summary>A chess program searches millions of positions with hand-written scoring rules and never changes. Which of the three traits does it have?</summary>
The first two: it takes in the position and chooses a move toward winning. It does not learn. It is AI under a rational-action definition, and was a central example of AI for decades.
</details>

<details><summary>Why might judging a machine by how human it seems reward the wrong thing?</summary>
It rewards imitation, including imitation of human weaknesses. A system could improve its score by answering slowly or making arithmetic mistakes, which makes it less useful.
</details>

## Key terms

* **Artificial intelligence:** systems that take in information and choose outputs or actions in pursuit of goals; the exact boundary is disputed.
* **Rational agent:** a system that chooses the action expected to serve its goal best, given what it knows.
* **AI effect:** the tendency to stop calling a solved, routine task AI.

## Sources

* J. McCarthy, M. Minsky, N. Rochester and C. Shannon, [A proposal for the Dartmouth summer research project on artificial intelligence](http://jmc.stanford.edu/articles/dartmouth/dartmouth.pdf), 1955.
* S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, chapter 1.

Next in this topic: [[The Turing Test and Its Critics]].
