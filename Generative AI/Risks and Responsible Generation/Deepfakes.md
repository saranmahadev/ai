In early 2024 an employee in Hong Kong joined a video call with the finance chief and several colleagues, and then made 15 transfers worth about 25 million US dollars. Everyone else on the call was fake. A **deepfake** is generated or altered media that shows a real person doing or saying what they never did.

**You need:** [[Watermarking and Synthetic Media Provenance]] and [[Voice Cloning and Speaker Adaptation]].

## The employee had doubts

The [case](https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/), at the engineering firm Arup, is worth a closer look. The first message, by email, had looked suspicious to him. It was the **video call** that settled his doubts. He saw the people he knew and heard their voices.

That is the heart of the problem. Seeing someone has always been the strongest proof we have. It no longer is.

## Can you tell?

Most people think they can. A [review of 56 studies](https://doi.org/10.1016/j.chbr.2024.100538) with over 86,000 participants (2024) found that people detected deepfakes at about the rate of a coin toss.

Old advice about counting fingers or watching for blinking fails as soon as the next model fixes it, and does harm in the meantime, because a fake *without* the flaw then looks proven.

## Why a detector is not the answer either

Software does better than people in tests. But look at what a good detector means where real videos are far more common than fakes:

```python
def flagged(videos, share_fake, catches, false_alarm):
    fake = videos * share_fake
    hits, mistakes = fake * catches, (videos - fake) * false_alarm
    return hits, mistakes, hits / (hits + mistakes)

for name, share in (("bank calls after a tip-off", 0.30), ("videos uploaded to a site", 0.001)):
    hits, mistakes, right = flagged(1_000_000, share, catches=0.95, false_alarm=0.02)
    print(f"{name:27} {hits:8,.0f} fakes caught, {mistakes:7,.0f} real ones accused → a flag is right {right:.0%} of the time")
```

```output
bank calls after a tip-off   285,000 fakes caught,  14,000 real ones accused → a flag is right 95% of the time
videos uploaded to a site        950 fakes caught,  19,980 real ones accused → a flag is right 5% of the time
```

The same detector is useful in the first setting and nearly useless in the second, where 19 in 20 accusations hit real videos. It is the arithmetic of rare events ([[Bayes Theorem]]). And that is a detector at its best, on kinds of fakes it has seen. New ones get past it.

Use detectors to decide what a person should look at. Never let one decide alone.

## What does work: check by another route

Since the picture cannot prove who it is, do not ask the picture.

* **Call back** on a number you already have, not one you were given.
* **Agree on a word** in the family or the team that is never written down.
* **Make big actions need two people,** whatever anybody says on a call. A rule like this would have stopped the transfers in Hong Kong, however good the fake.
* **Be wary of hurry and secrecy.** Almost every such fraud demands both.

These defences do not care how good the technology gets. That is why they are the right ones.

For published media, the counterpart is **provenance**: a signed record of where a picture came from and how it was edited. It can prove that something is genuine. The absence of a record proves nothing.

## The liar's gift

There is a second harm, quieter than fraud. Once anything *can* be fake, a real recording can be dismissed as one. Someone caught on tape need only say "deepfake". This is called the **liar's dividend**, and better fakes make it grow.

## Who is hurt most

Money makes the headlines. The most common use is another: sexual images of real people, overwhelmingly women and girls, made without consent. The pictures are false and the harm is real.

If you build tools that generate people, this is the abuse to plan for first. Refuse to make sexual or degrading images of real people, refuse requests to imitate an identifiable person without their permission, keep records that help in an investigation, and make reporting easy and removal fast.

## The law

*Checked January 2027; rules change, and this is not legal advice.* In the EU, those who publish deepfakes have had to [label them](https://artificialintelligenceact.eu/article/50/) since 2 August 2026, with lighter duties for clearly artistic or satirical work. Generators must mark their output in a way machines can read, and an [amendment](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act) of July 2026 bans apps made for "undressing" people in pictures, from 2 December 2026. In the United States, the Take It Down Act (2025) makes it a crime to publish intimate images without consent, including generated ones, and requires platforms to remove them within 48 hours of a request. Many other countries have their own rules.

## Practise

<details><summary>Your manager calls by video, sounds right, and asks you to buy gift cards urgently and quietly. What do you do?</summary>
End the call and ring back on the number you already have. Hurry and secrecy are the warning, not the picture.
</details>

<details><summary>A detector is 95% accurate. Why might most of its alarms be wrong?</summary>
If fakes are rare, even a small false-alarm rate on the huge number of real videos outnumbers the fakes it catches.
</details>

## Key terms

* **Deepfake:** synthetic media showing a real person doing or saying what they did not.
* **Liar's dividend:** the benefit liars get when real evidence can be dismissed as fake.
* **Provenance:** a verifiable record of where media came from.
