# search.py – Semantic Search Engine Core
"""
Docstring for search
This file implements the core logic of the semantic search system.

Its purpose is to connect all components of the project and perform
a complete semantic retrieval pipeline.

It takes a natural language query and returns the most semantically
relevant documents based on vector similarity.

---

## Role in the System

`search.py` is the central coordinator of the project.

While:
- `embeddings.py` converts text into vectors.
- `similarity.py` computes similarity between vectors.
- `data.py` stores the knowledge base.

`search.py` connects everything and performs the actual search.

---

## Pipeline Implemented

The process implemented in this file is:

1. Text Query  
2. Query Embedding  
3. Document Embeddings  
4. Cosine Similarity  
5. Ranking  
6. Return Nearest Neighbors  

Which corresponds to:

Text → Embedding → Vector Space → Similarity → Ranking
"""

from embeddings import embed
from similarity import cosine
from data import documents

def search(query):
    query_vec = embed(query)

    scores = []

    for doc in documents:
        doc_vec = embed(doc)
        score = cosine(query_vec, doc_vec)
        scores.append((doc, score))

    # sort by similarity descending
    scores.sort(key=lambda x: x[1], reverse=True)

    return scores
