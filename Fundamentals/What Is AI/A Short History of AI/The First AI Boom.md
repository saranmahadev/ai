Between the 1940s and the early 1970s the field got its name, its first programs and its first learning machine, then ran into limits its founders had not expected.

**You need:** [[A Short History of AI]].

## Before the name

* **1943:** Warren McCulloch and Walter Pitts [modelled a neuron](https://doi.org/10.1007/BF02478259) as a unit that fires when enough inputs are active, and showed that networks of them can compute logical functions.
* **1950:** Alan Turing asked whether machines can think and proposed [[The Turing Test and Its Critics|the imitation game]]. He also suggested building a "child machine" and educating it, which is machine learning in outline.

## A name and a programme

The 1956 Dartmouth workshop gave the field its name. Around it came the first working programs. Allen Newell, Herbert Simon and Cliff Shaw's **Logic Theorist** proved theorems from mathematical logic. In 1958 John McCarthy created **Lisp**, the main language of AI research for decades.

The central idea was [[Search]]: describe a problem as states and moves, then explore moves until you reach a goal. Arthur Samuel's checkers program went further and improved its evaluation of positions through play.

## The first learning machine

In 1958 Frank Rosenblatt described the [**perceptron**](https://doi.org/10.1037/h0042519), a unit that learns its own weights from examples, the method you ran in [[Learning a Spam Filter in Python]]. It caused great excitement. In 1969 Marvin Minsky and Seymour Papert's book *Perceptrons* showed that a single layer cannot represent some simple patterns, such as "one input or the other but not both". Networks with more layers can, but nobody yet had a practical way to train them, and interest moved away.

## Why one layer is not enough

A single unit draws one straight line between "yes" and "no". "One or the other but not both" needs the two yes corners, which sit diagonally, on the same side, and no straight line does that. Hidden layers combine several lines, but in 1969 there was no good way to learn where to put them.

## Why the boom ended

Programs that worked on tiny "micro-worlds" failed to grow. The number of possibilities in a search multiplies with every step, a problem called **combinatorial explosion**. Machine translation met a different wall: words have many meanings, and choosing needs knowledge of the world. A 1966 US report (ALPAC) judged progress poor and funding fell. In Britain, the 1973 Lighthill report criticised the field's failure to scale, and support was cut there too.

The lesson that lasted: intelligence needs a great deal of **knowledge**, not only clever search. The next era acted on it.

## Questions to test yourself

<details><summary>What could a single perceptron not do, and why did it matter?</summary>
It cannot represent patterns that no single straight boundary separates, such as exclusive or. It mattered because it showed a real limit at a time when no one could train deeper networks.
</details>

<details><summary>What is combinatorial explosion?</summary>
The number of possibilities grows multiplicatively with problem size, so a method that searches them all becomes impossible on problems only slightly larger than the ones it solved.
</details>
