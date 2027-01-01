How could a machine learn that *maison* means *house* if nobody ever tells it? Give it enough sentences in both languages, and the answer falls out of the counting.

**You need:** [[Sequence-to-Sequence Models]] and [[Encoder-Decoder Architectures with Attention]].

## A dictionary from nothing

You have pairs of sentences that mean the same. You do not know which word goes with which. Start by assuming that every word could match every other, then repeat two steps:

1. Within each pair, share out the credit for each foreign word among the English words, by current belief.
2. Recount: a pair of words that gets a lot of credit across many sentences becomes more believable.

```python
from collections import defaultdict

pairs = [("the house", "la maison"), ("the flower", "la fleur"), ("blue house", "maison bleue"), ("blue flower", "fleur bleue"),
         ("the small house", "la petite maison")]
pairs = [(e.split(), f.split()) for e, f in pairs]
english = sorted({w for e, _ in pairs for w in e})
french = sorted({w for _, f in pairs for w in f})
t = {(f, e): 1 / len(french) for f in french for e in english}        # t[f, e]: chance that e is written as f

def best(e):
    f = max(french, key=lambda f: t[f, e])
    return f"{e}={f} {t[f, e]:.0%}"

for step in range(1, 21):
    count, total = defaultdict(float), defaultdict(float)
    for e_words, f_words in pairs:
        for f in f_words:
            share = sum(t[f, e] for e in e_words)
            for e in e_words:
                count[f, e] += t[f, e] / share                         # split the credit
                total[e] += t[f, e] / share
    t = {(f, e): count[f, e] / total[e] for f, e in t}                 # recount
    if step in (1, 5, 20):
        print(f"round {step:2}: " + "  ".join(best(e) for e in english))
```

```output
round  1: blue=bleue 50%  flower=fleur 50%  house=maison 44%  small=la 33%  the=la 44%
round  5: blue=bleue 94%  flower=fleur 94%  house=maison 90%  small=petite 79%  the=la 90%
round 20: blue=bleue 100%  flower=fleur 100%  house=maison 100%  small=petite 96%  the=la 100%
```

"House" appears with *maison* every time, but with *la* and *bleue* only sometimes, so *maison* keeps gaining. Once "the" is settled as *la*, the remaining words are easier, and "small" is worked out by elimination, from a **single** sentence.

This is IBM Model 1, from [1993](https://aclanthology.org/J93-2003/), and it is the same guess-and-recount idea as in [[Gaussian Mixtures and EM]].

## Why words are not enough

A dictionary gives *bleue maison* for "blue house"; French wants *maison bleue*. German may hold the verb back to the very end. "Bank" is *banque* or *rive* depending on the sentence. One word can become three, or none.

For twenty years systems translated phrase by phrase and then shuffled. The change came with networks that read the **whole** sentence, then write the translation word by word, looking back with **attention** at the part that matters. Attention was invented for translation. What it learns looks much like the word table above, except that it is worked out afresh for each sentence.

The Transformer was introduced as a translation model too.

## Is the translation good?

There is no single right answer. Automatic scores compare with a human translation:

* **BLEU** counts shared word sequences. Cheap, and blind to meaning: a fine translation in other words scores badly.
* **Learned scores** such as [COMET](https://arxiv.org/abs/2009.09025) (2020) use a network trained on human judgements, and agree with people better.

Neither will notice that a "not" went missing in an otherwise perfect sentence. For anything important, a person who reads both languages must look.

## What goes wrong

* **Fluent and false.** Older systems made broken sentences, which at least warned you. Modern ones write beautifully even when they have misunderstood.
* **Gender.** Turkish *o* means he, she or it. Systems have tended to produce "he is a doctor, she is a nurse", repeating what is common in their training text.
* **Few-resource languages.** Thousands of languages have little text in pairs. Training one model on many languages lets the rare ones borrow from their relatives ([[Multi-Task Learning]]). Quality still falls steeply.
* **One sentence at a time.** "It was broken" cannot be translated into French without knowing what "it" was. Give the system the paragraph.
* **Names, numbers and units** deserve an automatic check: they should come out as they went in.

## Choosing

A dedicated translation system is cheap, fast and steady for large volumes. A large language model does well with context, tone and instructions ("keep it informal, leave product names alone"), costs more, and now and then adds or drops something. Try both on fifty of your own texts, judged by someone who speaks the language.

## Practise

<details><summary>If "small" and *petite* appear together in only one sentence, how did the program work out the pair?</summary>
The other words of that sentence were claimed by better-supported partners, so *petite* was the only one left for "small".
</details>

<details><summary>A back-translation into English matches your original. Is the translation good?</summary>
Not necessarily. The same system can undo its own mistake on the way back, and awkward style does not show.
</details>

## Key terms

* **Parallel text:** the same content in two languages, sentence by sentence.
* **Word alignment:** which words in one sentence correspond to which in the other.
