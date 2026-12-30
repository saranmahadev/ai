Turning text into speech means deciding **how to say it** (sounds, timing, melody) and then producing the waveform.

**You need:** [[Vocoders and Neural Audio Synthesis]].

![Text becomes phonemes, then a spectrogram, then a waveform.](_figures/tts.svg)

## The stages

1. **Normalise** the text: "Dr." and "$5" must become words.
2. Convert to **phonemes**, the sounds.
3. An **acoustic model** predicts a spectrogram, including duration and pitch.
4. A **vocoder** produces audio.

```python
import re
NUMBERS = {"5": "five", "2": "two"}
def normalise(text):
    text = text.replace("Dr.", "Doctor")
    return re.sub(r"\$(\d)", lambda m: NUMBERS[m.group(1)] + " dollars", text)

print(normalise("Dr. Lee paid $5."))

rate, hop = 22050, 256
for seconds in (1, 10):
    print(f"{seconds:2} s of speech: {seconds * rate:7,} samples, {seconds * rate // hop:4} spectrogram frames")
```

```output
Doctor Lee paid five dollars.
 1 s of speech:  22,050 samples,   86 spectrogram frames
10 s of speech: 220,500 samples,  861 spectrogram frames
```

The acoustic model works at under a hundred frames a second; the vocoder fills in hundreds of samples per frame.

## Prosody

The same words can be a question, a statement or sarcasm. Rhythm and melody are what make speech sound natural, and text only partly determines them.

[Tacotron 2](https://arxiv.org/abs/1712.05884) set the two-stage pattern. Many recent systems instead generate codec tokens directly from text, like a language model.

## Practise

<details><summary>Why is text normalisation hard?</summary>
The same symbols read differently in context: "1998" as a year or a number, "St." as street or saint.
</details>

## Key terms

* **Phoneme:** a unit of sound that distinguishes words.
