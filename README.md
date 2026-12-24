# Doc QA — RAG Lite

Ask questions over your own text files and get answers **with citations**,
using retrieval-augmented generation (RAG) in pure Python — no API key,
no installs.

## How it works
1. **Chunk** — documents are split into overlapping chunks.
2. **Retrieve** — TF-IDF scores chunks against your question.
3. **Answer** — the best chunks are quoted back with `[file:chunk]` citations,
   or the tool says it does not know instead of guessing.

```bash
python examples/demo.py "What is the semester fee deadline?"
python -m unittest discover -s tests -v
```

## Why TF-IDF, not embeddings?
It is explainable, dependency-free and fast for small document sets — and it
makes the retrieval step visible, which is the part most RAG demos hide.
Embeddings + a vector store are the natural upgrade path.

Author: Priyanshu Kumar Sharma — B.Tech CSE, Assam down town University.
