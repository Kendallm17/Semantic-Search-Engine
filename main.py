""" main.py – System Entry Point

This file is the execution entry point of the semantic search system.

It is responsible for:
- Sending a natural language query to the search engine.
- Receiving the ranked results.
- Displaying the similarity scores.

---

## Role in the Architecture

`main.py` does not implement intelligence.

It simply triggers the pipeline:

Query → Embedding → Vector Space → Similarity → Ranking → Output
"""
from search import search

results = search("how does AI work")

for doc, score in results:
    print(f"{score:.3f} -> {doc}")
