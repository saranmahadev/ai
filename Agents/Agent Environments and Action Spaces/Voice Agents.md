On the phone, a pause of two seconds means: "Hello? Are you still there?" In a chat, nobody would notice. An agent that speaks has to do the same work as others, against the clock, without showing anything, and while the other person keeps interrupting.

**You need:** [[Asking Before Acting]] and [[Voice Assistants and Speech-to-Speech]].

## Where the time goes

People answer each other within about a quarter of a second. Up to one second feels slow, and beyond that, broken. The usual chain is: notice that the person has finished, turn speech into text, think, turn text into speech.

```python
steps = {"notice that they have finished": 500, "speech to text": 150, "first words from the model": 400, "first sound of the voice": 150}
total = sum(steps.values())
for name, ms in steps.items():
    print(f"{name:32} {ms:4} ms  {'#' * (ms // 25)}")
print(f"until the first sound: {total} ms;  with a look-up of 1200 ms in between: {total + 400 + 1200} ms")
```

```output
notice that they have finished    500 ms  ####################
speech to text                    150 ms  ######
first words from the model        400 ms  ################
first sound of the voice          150 ms  ######
until the first sound: 1200 ms;  with a look-up of 1200 ms in between: 2800 ms
```

The figures are typical, and not measured here. Two things stand out.

The biggest item is **waiting for silence**. Too short, and the agent cuts people off when they stop to think. Too long, and it drags. Better systems listen to **what** was said. "My number is..." isn't finished, however long the pause.

And a **tool call** in the middle breaks everything. The agent must do what people do: "One moment, I'll look that up." Say it **before** the call, and not after.

## Everything overlaps

Don't wait for one step to end before the next begins. While the person is speaking, text is already being produced. As soon as the model has its first sentence, the voice begins, and the rest follows.

And if the person cuts in, the agent must **stop at once**, and remember what it had really **said**. The text was finished long ago, but the person heard only half. If the record claims that the agent said "...and it costs 40 euros", and the person never heard that, the conversation goes wrong from there.

## Speaking isn't reading aloud

* **Short.** One thought per turn. Nobody can remember a list of seven by ear. Offer two, and say that there are more.
* **No links, no tables, no bold type.**
* **Numbers in groups.** "Zero two zero, seven nine, four six."
* **Repeat what counts.** "That's Tuesday the fourth, at half past three. Right?" Speech recognition gets names, numbers and letters wrong most of all. For anything that is booked or paid for, confirm it ([[Asking Before Acting]]).

## Instructions for two models

The prompt now has a second reader, the voice. "Dr. Lee, 5 St. John St." can be read out quite absurdly. Have the model write for the ear, or convert it in code.

Long thinking doesn't fit. So many systems use a quick model for the conversation, and hand hard questions to a slower one in the background, while the first keeps talking.

## When to hand over

* The person asks for a human. At once, and without discussion.
* Two misunderstandings in a row.
* Anger, distress, emergency.

Pass on what has been said so far, so that the person needn't begin again.

## Honesty and security

* **Say that it's a machine.** In the EU this is a duty under the AI Act, and elsewhere increasingly so too. It's right in any case, as the voices are hardly to be told apart any more.
* **A voice proves nothing.** It can be copied ([[Deepfakes]]). Never let the sound of a voice unlock an account.
* **Recordings** need consent in many countries.

## How do you test it?

With sound, and not with text. Play it real recordings: accents, street noise, two people in the room, a child, someone who corrects themselves ("the fifth, no, the sixth"). Measure the time to the first sound for the slowest 5% of turns, and not only the average. It's the slow ones that people remember.

## Practise

<details><summary>The agent often interrupts elderly callers. Which setting do you look at?</summary>
The pause after which it thinks the person has finished. Make it longer, or judge by whether the sentence is complete.
</details>

<details><summary>Why must the agent know at which word it was interrupted?</summary>
Otherwise it assumes that the person knows something they never heard.
</details>

## Key terms

* **End-of-turn detection:** deciding whether somebody has finished speaking, or is only pausing.
* **Barge-in:** the person speaks while the agent is speaking.
* **Time to first sound:** the delay that the caller really notices.
