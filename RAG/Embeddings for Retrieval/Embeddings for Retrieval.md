Turning a chunk of text into a vector is already covered in Math; this section is about the retrieval-specific engineering on top of that: which kind of model produces the vector, how to make it accurate for a narrow domain, and how to shrink it without losing what makes search work.

Topics in this section:

* [[Bi-Encoders and Dense Embeddings]]: encoding queries and documents separately so they can be compared by a single vector each.
* [[Cross-Encoders and Re-Rankers]]: scoring a query and a document together, for accuracy a bi-encoder can't match.
* [[Domain-Adapting Embedding Models]]: fine-tuning a general-purpose embedding model for a specific collection.
* [[Choosing an Embedding Model]]: a shortlist from the ranking, and a decision from your own questions.
* [[Multi-Vector and Late-Interaction Retrieval]]: representing a document as many vectors instead of one.
* [[Embedding Quantization for Retrieval]]: shrinking embeddings to fit a large index in memory.
