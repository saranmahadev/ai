Knowledge also lives in diagrams, screenshots, slides and scans.

**You need:** [[Dense Retrieval]] and [[Contrastive Learning]].

## Why text extraction is not enough

A wiring diagram, a chart or a screenshot of a settings page may hold the whole answer, with hardly any text. Parsing it gives a few stray labels, so it is never retrieved.

## Three designs

| Design | How | Trade-off |
| --- | --- | --- |
| describe | caption each image with a model, index the text | simple; loses detail |
| shared space | embed images and text together ([CLIP](https://arxiv.org/abs/2103.00020)) | direct; weak on dense text |
| page images | embed pictures of pages with many vectors ([ColPali](https://arxiv.org/abs/2407.01449)) | keeps layout; more storage |

## Shared-space search

```python
import numpy as np
unit = lambda v: np.array(v, float) / np.linalg.norm(v)
index = {"wiring diagram (image)": unit([0.9, 0.1, 0.2]), "sales chart (image)": unit([0.1, 0.9, 0.3]),
         "safety notes (text)": unit([0.5, 0.0, 0.9])}                     # made-up embeddings
query = unit([0.8, 0.2, 0.1])                                              # "how is the sensor connected?"
for name, v in sorted(index.items(), key=lambda kv: -(kv[1] @ query)):
    print(f"{float(v @ query):.2f}  {name}")
```

```output
0.99  wiring diagram (image)
0.57  safety notes (text)
0.37  sales chart (image)
```

The retrieved **image** is then given to a vision-language model ([[Vision-Language Models]]).

## Reading the ranking

The wiring diagram scores 0.99, ahead of the safety text and the sales chart, so an image can be the best match for a text question. In real shared-space models, scores between images and text are often on a different scale from text-to-text scores, so ranking them together needs care: search each kind separately and merge by rank, as in [[Hybrid Retrieval Fusion]].

## Not worth it when

Your documents are essentially text. Try good parsing first.

## Practise

<details><summary>Why might a caption fail for a circuit diagram?</summary>
It cannot record every connection and value a later question may ask about.
</details>

## Key terms

* **Multimodal retrieval:** searching across kinds of content.
