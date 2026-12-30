In 1950 Alan Turing replaced the vague question "can machines think?" with a game that could actually be played. Seventy years of argument about that game show why measuring intelligence is so much harder than it sounds.

**You need:** [[What Counts as AI]].

## The imitation game

Turing's paper [Computing Machinery and Intelligence](https://doi.org/10.1093/mind/LIX.236.433) proposed this: a human interrogator exchanges typed messages with two hidden parties, one a person and one a machine, and tries to tell which is which. If the interrogator cannot do so reliably, we should be as willing to credit the machine with thinking as we are to credit a person, whose mind we also only know through behaviour.

The design is clever in two ways. Text removes appearance and voice, so only conversation counts. And the interrogator may ask anything, so no narrow skill is enough.

Turing also made a prediction: in about fifty years, an average interrogator would have no better than a 70% chance of identifying correctly after five minutes of questioning.

## Three serious objections

**Fooling is not understanding.** In 1966 Joseph Weizenbaum's program ELIZA imitated a therapist by turning your sentences back into questions: "I am unhappy" became "Why do you say you are unhappy?". It had no model of anything, yet some users confided in it. A test that depends on the judge can be passed by exploiting the judge.

**The Chinese room.** In 1980 the philosopher John Searle [asked us to imagine](https://doi.org/10.1017/S0140525X00005756) a person who knows no Chinese, sitting in a room with a rule book for turning Chinese symbols into other Chinese symbols. From outside, the room converses fluently. The person inside understands nothing. So, Searle argued, running the right program cannot by itself produce understanding.

The best-known reply is that the person is only one part, and the whole system of person, book and papers might understand even though the person does not. Searle answered that he could memorise the book and still not understand. Philosophers have not settled it, and no experiment on the outside of the room can.

**Human likeness is the wrong target.** Aeroplanes are not judged by whether birds mistake them for birds. A useful system may be far better than people at some things and worse at others, and the game punishes both.

## What each objection attacks

The three objections are different. ELIZA says the judge can be fooled. The Chinese room says that even a perfect performance might involve no understanding. The aeroplane point says that resembling a person was never the aim. A better test answers only the first.

## Tests built to be harder to fake

Researchers looked for questions that cannot be dodged with small talk. A **Winograd schema** is a sentence pair where changing one word changes what a pronoun refers to:

> The trophy does not fit in the suitcase because it is too **big**. (What is too big? The trophy.)
> The trophy does not fit in the suitcase because it is too **small**. (What is too small? The suitcase.)

Grammar does not decide it; knowing about objects and sizes does. Hector Levesque and colleagues proposed a set of these in 2011. Within about a decade, large neural models scored high on it. A larger follow-up set, [WinoGrande](https://arxiv.org/abs/1907.10641), was built partly because models could exploit statistical clues in the original style of question.

That pattern repeats across the field: a test is proposed, systems pass it, and we learn that passing needed less than we assumed.

## Has the Turing test been passed?

A [2025 preregistered study](https://arxiv.org/abs/2503.23674) by Cameron Jones and Benjamin Bergen ran the three-party version with five-minute chats. A large language model (GPT-4.5) told to adopt a human persona was judged to be the human 73% of the time, more often than the real person it was paired against. The same study's older baselines, ELIZA and GPT-4o without that prompt, scored far below chance.

Read this carefully. It shows that in short text conversations, this system with this instruction could not be told apart from a person. It does not settle whether the system understands, can do a person's job, or would hold up over a week. The instruction mattered a great deal, which tells you the test measures a performance as much as an ability.

## What to take from it

A benchmark is a stand-in for the thing you care about. The Turing test stands in for "thinking", and every later course will meet the same gap between a score and a capability: see [[Measuring Performance]].

## Questions to test yourself

<details><summary>What does the Chinese room argument claim that a behavioural test cannot detect?</summary>
The difference between producing the right symbols and understanding what they mean. By construction, the room's outward behaviour is the same either way.
</details>

<details><summary>A chatbot passes a five-minute Turing test. Name two things you still do not know about it.</summary>
For example: whether it can do a task that takes hours, whether it stays consistent over long conversations, whether its factual statements are right, and whether anything like understanding is involved.
</details>

## Key terms

* **Turing test:** judging a machine by whether an interrogator can tell its typed conversation from a person's.
* **Chinese room:** Searle's thought experiment that following symbol rules need not involve understanding.
* **Winograd schema:** a pronoun puzzle whose answer depends on knowledge about the world.
