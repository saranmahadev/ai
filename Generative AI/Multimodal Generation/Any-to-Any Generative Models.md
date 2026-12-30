An **any-to-any** system accepts and produces several kinds of data: text, images, audio, video.

**You need:** [[Unified Multimodal Generation]].

## Pairs grow quickly

```python
for m in (2, 3, 5):
    print(f"{m} modalities: {m * m} input→output directions, against {2 * m} encoders and decoders around one core")
```

```output
2 modalities: 4 input→output directions, against 4 encoders and decoders around one core
3 modalities: 9 input→output directions, against 6 encoders and decoders around one core
5 modalities: 25 input→output directions, against 10 encoders and decoders around one core
```

Building one model per direction does not scale. A **shared core** with one encoder and decoder per modality does.

## What is hard

* Data for rare directions (sound to 3D) is scarce.
* Modalities differ enormously in size: a second of video dwarfs a sentence, so training must balance them.
* A shared model can be strong at one thing and weak at another, so evaluate each direction.
* Safety filtering has to cover every output type.

## Practise

<details><summary>How can a system handle a direction it was never trained on?</summary>
Sometimes by chaining through text or the shared space, with errors accumulating at each hop.
</details>

## Key terms

* **Modality:** a type of data.
