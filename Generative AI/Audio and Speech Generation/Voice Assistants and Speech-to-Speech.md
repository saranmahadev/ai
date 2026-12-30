A voice assistant has to listen, understand and answer **quickly enough to feel like conversation**. It can be built as a chain of separate models, or as one model that takes speech in and gives speech out.

**You need:** [[Speech Recognition]] and [[Text-to-Speech Pipelines]].

![The chain passes speech to text, to a language model and back to speech. A speech-to-speech model goes from audio tokens to audio tokens.](_figures/voice.svg)

## The chain

1. **Voice activity detection:** is someone speaking?
2. **Speech recognition:** audio to text.
3. **Language model:** text to a reply.
4. **Speech synthesis:** text to audio.

Each part can be chosen, tested and replaced on its own, and every turn leaves a text record. It has two costs. Delays **add up**. And text throws away tone, hesitation and laughter, so a sarcastic "great" arrives as "great".

## Where the time goes

The numbers below are illustrative. The point is the arithmetic: waiting for each stage to finish costs far more than passing partial results along (**streaming**).

```python
# milliseconds: (time until the first piece of output, time until everything is done)
stages = {"end of turn": (600, 600), "recognition": (150, 400),
          "language model": (300, 1500), "synthesis": (150, 900)}

wait_for_all = sum(done for _, done in stages.values())
streaming = sum(first for first, _ in stages.values())
print(f"each stage waits for the last: {wait_for_all} ms before you hear anything")
print(f"stages stream into each other: {streaming} ms")
```

```output
each stage waits for the last: 3400 ms before you hear anything
stages stream into each other: 1200 ms
```

The largest single part of the streaming figure is not a model at all. It is **deciding that you have finished**.

## Knowing when to answer

The simplest rule: answer after a silence of a set length. Below, `1` is a slice of 100 ms with speech and `0` without. The speaker pauses to think, then carries on.

```python
speech = [1]*8 + [0]*4 + [1]*6 + [0]*12          # "book a table … for two"  then done

def end_of_turn(frames, silence_needed):
    quiet = 0
    for i, voiced in enumerate(frames):
        quiet = 0 if voiced else quiet + 1
        if quiet == silence_needed:
            return i + 1

last_word = 18                                    # speech really ends after 1800 ms
for frames_needed in (3, 6, 10):
    at = end_of_turn(speech, frames_needed)
    verdict = "cut the speaker off" if at < last_word else f"answered {(at - last_word) * 100} ms after the last word"
    print(f"wait {frames_needed * 100:4} ms of silence: {verdict}")
```

```output
wait  300 ms of silence: cut the speaker off
wait  600 ms of silence: answered 600 ms after the last word
wait 1000 ms of silence: answered 1000 ms after the last word
```

## Reading the three settings

A short wait interrupts someone who is only thinking. A long wait feels slow on every turn. No single number suits both, which is why better systems also look at **what was said**: "book a table…" is clearly unfinished.

They must also handle **barge-in**: when you start talking over the assistant, it has to stop its audio at once and listen. That needs echo cancellation, or the assistant interrupts itself on hearing its own voice.

## One model, speech to speech

A speech-to-speech model turns audio into tokens with a neural codec ([[Vocoders and Neural Audio Synthesis]]) and predicts the reply's audio tokens directly. It can keep tone, and can respond to overlap. [Moshi](https://arxiv.org/abs/2410.00037) models the user's speech and its own as two parallel streams, so both can talk at once, and reports about 200 ms of delay in practice. It also writes its words as text just ahead of the audio, which improved what it says.

## Choosing

| | Chain | Speech to speech |
| --- | --- | --- |
| delay | higher, needs care | lower |
| tone and interruptions | mostly lost | can be kept |
| checking what it said | text at every stage | harder |
| swapping parts, tools, languages | easy | limited |

For a phone line that books appointments and must be auditable, the chain is usually the safer start. For companionable or coaching conversation, where timing and tone are the product, speech to speech is worth its limits.

## Where it goes wrong

* Names, numbers and addresses are misheard. **Read them back** before acting.
* Accents, noise and telephone audio lower accuracy, unevenly across speakers. Test with your own callers.
* A natural voice can be mistaken for a person, or cloned to deceive ([[Voice Cloning and Speaker Adaptation]]). Say that it is an assistant.

## Practise

<details><summary>A chain takes 3 seconds to reply. What would you change first?</summary>
Stream each stage into the next, then tune how the end of a turn is detected.
</details>

<details><summary>What can a speech-to-speech model notice that a chain cannot?</summary>
Anything text drops: tone of voice, hesitation, laughter and speech that overlaps.
</details>

## Key terms

* **Barge-in:** the user interrupting while the system is speaking.
* **Full duplex:** listening and speaking at the same time.
