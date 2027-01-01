Is this review pleased or angry? **Sentiment analysis** sorts text by feeling. It looks like the easiest task in language, and it shows nicely why word counting runs out.

**You need:** [[Word Embeddings]] and [[Text Classification with Naive Bayes]].

## Count the words

List good words and bad words, and count. Or let a classifier learn the weight of each word from labelled reviews. For long reviews this works well, about 80 to 90% right, because people who like something usually say so more than once.

Then look at what it cannot see:

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

good = ["good food", "great service", "the food was great", "a good place", "not bad at all", "not bad",
        "loved the food", "good value", "great place", "tasty food"]
bad = ["bad food", "awful service", "the food was awful", "a bad place", "not good at all", "not good",
       "hated the food", "bad value", "awful place", "bland food"]
texts, labels = good + bad, [1] * 10 + [0] * 10

tests = ["the service was good", "the service was not good", "not bad", "never great"]
for name, size in (("single words", (1, 1)), ("words and pairs", (1, 2))):
    model = make_pipeline(CountVectorizer(ngram_range=size), LogisticRegression()).fit(texts, labels)
    print(name)
    for t, p in zip(tests, model.predict_proba(tests)[:, 1]):
        print(f"   {t:24} {'good' if p > 0.5 else 'bad ':4} ({p:.0%} sure it is good)")
```

```output
single words
   the service was good     good (56% sure it is good)
   the service was not good good (56% sure it is good)
   not bad                  bad  (44% sure it is good)
   never great              good (71% sure it is good)
words and pairs
   the service was good     good (58% sure it is good)
   the service was not good bad  (40% sure it is good)
   not bad                  good (60% sure it is good)
   never great              good (69% sure it is good)
```

With single words, "good" and "not good" get exactly the same score. "Not" is just another word, with no power over its neighbour. Pairs of words repair that, because "not good" becomes a feature of its own. But the model must have **seen** the pair. "Never great" was not in the training data and still passes as praise, and "not a particularly good meal" has too many words in between.

Networks that read words in order and in context learn that "not" turns things round, for words they have never seen it with. That is why they took over this task.

## What stays hard

* **Irony.** "Wonderful, another two-hour delay." Every word is cheerful.
* **Mixed feelings.** "The food was superb and the waiter ruined our evening." One label is wrong whichever you choose. **Aspect-based** analysis asks about each thing separately: food positive, service negative. That is usually what the restaurant wanted to know.
* **Facts that carry a judgement.** "The battery lasts two hours." No feeling word at all, and every reader knows it is a complaint.
* **The field.** "Unpredictable" is praise for a film and a warning about brakes. A model trained on films can be backwards on cars.
* **Whose feeling?** "My sister hated it, I can't think why." Who is being asked about?

## What do you actually need?

Often not sentiment. "Angry customer" matters less than "customer about to leave" or "payment failed". Define the label by the **action** it should trigger, and it becomes easier to label, to test and to use.

## Choosing a method

| Situation | Start with |
| --- | --- |
| a quick baseline, or millions of texts on a small budget | word counts and logistic regression |
| a few thousand labelled examples of your own | a small pretrained model, fine-tuned |
| no labels yet, or labels that change often | a large language model with a clear prompt |

A large model is the quickest to start with. Measure it on a few hundred of your own labelled texts like anything else. And keep the baseline: if word counts reach 88% and the large model 90%, the difference may not be worth the cost.

## Use it with care

It is fairly reliable for **averages** ("are reviews getting worse since March?") and poor at judging **one person**. Dialects, second-language writers and some groups' everyday words are misread as negative more often. Do not use it to rate employees or screen applicants.

The [Stanford Sentiment Treebank](https://aclanthology.org/D13-1170/) (Socher and others, 2013) was built to study exactly how small words like "not" change a whole phrase.

## Practise

<details><summary>Why would a model that counts words call "I expected it to be great, amazing, unforgettable" positive?</summary>
It adds up three strongly positive words. That they describe an expectation that was disappointed is in the structure, not in the words.
</details>

<details><summary>Average sentiment fell in June. What would you check before blaming the product?</summary>
Whether the mix of writers, languages or subjects changed, and a sample of texts read by a person.
</details>

## Key terms

* **Sentiment analysis:** classifying text by the attitude it expresses.
* **Aspect-based sentiment:** a separate judgement for each thing mentioned.
