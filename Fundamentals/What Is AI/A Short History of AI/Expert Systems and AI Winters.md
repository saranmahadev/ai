If intelligence needs knowledge, why not collect an expert's knowledge as rules? That idea produced AI's first commercial success in the 1980s, and its limits produced another collapse.

**You need:** [[The First AI Boom]].

## Knowledge as rules

An **expert system** has two parts: a **knowledge base** of if-then rules gathered from specialists, and an **inference engine** that applies them to a case. The separation was the point: change the rules without rewriting the program.

* **DENDRAL**, begun at Stanford in the mid-1960s, helped work out molecular structures from chemical measurements.
* **MYCIN**, from the 1970s, recommended antibiotics for blood infections using several hundred rules, each with a confidence value. It did well in evaluation but was not used in routine care.
* **XCON**, used at Digital Equipment Corporation from about 1980, checked and completed computer orders, and saved the company real money.

Success brought investment, specialised "Lisp machines", and in 1982 Japan's ambitious Fifth Generation computer project.

## Why separating rules from engine mattered

A conventional program mixes what it knows with how it works, so changing a medical rule means rewriting code. With the two apart, a specialist's correction became one edited rule. It worked well with dozens of rules and grew hard with thousands that touched each other.

## Why it stalled

* **Getting the knowledge out was slow.** Experts do many things they cannot put into rules.
* **Rules interact.** With thousands of them, adding one could break others, and upkeep grew expensive.
* **Brittleness.** Just outside its rules, a system did not degrade gently; it gave nonsense with the same confidence.
* **No learning.** Every change was made by hand.

Around 1987 the market for specialised AI hardware collapsed as ordinary computers caught up, and many projects were dropped. This is usually called the second **AI winter**.

Expert systems did not vanish. Their descendants are the business rule engines that still run in banking and insurance, usually without being called AI. See [[Expert Systems and Their Limits]] for how they work.

## Questions to test yourself

<details><summary>What problem did separating the knowledge base from the inference engine solve, and what did it not solve?</summary>
It let people change knowledge without reprogramming. It did not solve the cost of collecting that knowledge, the interactions among many rules, or brittleness outside them.
</details>
