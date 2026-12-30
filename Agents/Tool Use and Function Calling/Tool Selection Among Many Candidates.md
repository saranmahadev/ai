With five tools a model can read all their descriptions. With five hundred, they crowd the context and get confused with each other.

**You need:** [[Retrieval Metrics: Precision, Recall, MRR and NDCG]].

## Retrieve the tools first

```python
from sklearn.feature_extraction.text import TfidfVectorizer
tools = {"get_weather": "current weather and forecast for a city",
         "send_email": "send an email message to a recipient",
         "search_calendar": "find meetings and events in the calendar",
         "create_event": "add a new meeting or event to the calendar",
         "convert_currency": "convert money between currencies using exchange rates",
         "track_parcel": "track delivery status of a parcel by tracking number"}
names = list(tools)
vec = TfidfVectorizer(stop_words="english")
index = vec.fit_transform(f"{n.replace('_', ' ')} {d}" for n, d in tools.items())

for request in ("what is the weather in Pune", "set up a meeting with Ravi", "has my package arrived"):
    scores = (index @ vec.transform([request]).T).toarray().ravel()
    top = [(names[i], round(float(scores[i]), 2)) for i in scores.argsort()[::-1][:2] if scores[i] > 0]
    print(f"{request!r}: {top}")
```

```output
'what is the weather in Pune': [('get_weather', 0.76)]
'set up a meeting with Ravi': [('create_event', 0.34)]
'has my package arrived': []
```

"Package" and "parcel" share no letters that this method sees, so the right tool is **not offered at all**. A tool the model never sees cannot be chosen: measure **recall**, and use embeddings or better descriptions.

```bench
id: tool-selection-filtering
title: Filter before choosing
fallback: Change how many tools are passed on and see whether the right one survives.
```

## Other measures

Group tools by domain and load a group on demand; give overlapping tools distinct names; remove tools that are never used.

## Practise

<details><summary>Why keep a few tools always available?</summary>
Common or essential ones, such as asking the user, should never be filtered out.
</details>

## Key terms

* **Tool retrieval:** choosing a shortlist of tools for one request.
