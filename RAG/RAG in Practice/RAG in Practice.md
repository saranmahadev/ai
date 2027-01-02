Everything in this subject so far has covered one piece of a RAG system at a time. This last section is about running the whole thing: the production architecture, what it costs to keep an index current, where it leaks data it shouldn't, and a capstone that follows one question through every stage this subject covered.

Topics in this section:

* [[Build a RAG System, Step by Step]]: a small, complete system you can run, test and extend.
* [[Production RAG Pipeline Architecture]]: how the pieces in this subject fit into one running system.
* [[Caching and Incremental Indexing]]: keeping an index current without rebuilding it from scratch.
* [[Reusing Answers to Similar Questions]]: quick and cheap, and dangerous in a way that is easy to miss.
* [[Cost and Latency of RAG Systems]]: where a RAG request actually spends its time and money, beyond the model call itself.
* [[Security and Data Leakage in RAG]]: what retrieval adds to the list of things that can go wrong with access and privacy.
* [[Capstone: A Question Answered, Traced from Query to Grounded Answer]]: one question, through chunking, embedding, retrieval, re-ranking and grounded generation, end to end.
