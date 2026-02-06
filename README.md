# Semantic Search Engine from Scratch (Vector-Based)

**Author:** Kendall Chinchilla Araya  
**Date:** 2026  
**Role:** Systems Engineer / AI Engineer in training  

---

## Project Overview

This project implements a **semantic search engine from scratch** using the fundamental principles of **vector spaces, embeddings, and cosine similarity**.

Instead of relying on keyword matching, the system represents both documents and queries as vectors in a continuous space and retrieves results based on **geometric proximity**.

In simple terms:

> The system does not understand text.  
> It searches for **points close to each other in a mathematical space**.

---

## Core Concept

The entire system is based on the following pipeline:

Text → Embedding → Vector Space → Similarity Search
Query → Embedding → Compare → Nearest Neighbors

Every document becomes a vector.  
Every query becomes a vector.  
Search becomes a **nearest neighbor problem**.

---

## Mathematical Foundations

This project is built on the following applied mathematics concepts:

### 1. Vector Representation
- Each text is mapped to a vector in ℝⁿ.
- A vector represents semantic meaning.

### 2. Vector Operations
- Vector addition
- Dot product
- Norm (magnitude)
- Projection
- Cosine similarity

### 3. Distance and Similarity
Similarity between two texts is computed using:
cos(A, B) = (A · B) / (||A|| * ||B||)


This measures the **angle** between vectors, not their raw size.

---

## Why This Is a Semantic Search Engine

Traditional search: "learn AI" → keyword matching

Semantic search:
"learn AI" → embedding → vector
"study machine learning" → embedding → vector
→ similar vectors → relevant result


The system does not compare words.  
It compares **geometric positions in vector space**.

---

## Technical Stack

- Python 3.x
- NumPy
- Vector mathematics
- Custom embedding function (conceptual)
- Cosine similarity
- Linear algebra (no external ML frameworks)

---

## Project Structure
<img width="281" height="145" alt="image" src="https://github.com/user-attachments/assets/d474112f-40c9-44ca-8bfd-6f2c61463bc9" />


---

## Example Flow

### Step 1 – Store documents

```python
docs = [
  "I want to learn artificial intelligence",
  "Italian pizza recipe",
  "Machine learning course"
]
```
Each document becomes a vector.

### Step 2 – Query

query = "how to study AI"

Query becomes a vector.

--------------------------------------------------

### Step 3 – Similarity

The system computes cosine similarity between the query vector and all document vectors.

The document with the highest cosine similarity is returned.

--------------------------------------------------

### Key Insight

This project demonstrates a fundamental truth of modern AI:

"Most intelligent systems are not reasoning engines.
They are high-dimensional geometric search engines."

--------------------------------------------------

### Learning Goals Achieved

This project covers:

- Thinking in vectors instead of raw values
- Understanding embeddings as geometric representations
- Applying linear algebra to real AI problems
- Building semantic systems without black-box frameworks
- Designing AI systems from first principles

--------------------------------------------------

### Final Statement

This repository represents a from-scratch implementation of the core idea behind modern AI systems such as:

- ChatGPT memory systems
- Google semantic search
- Recommendation engines
- RAG pipelines
- Knowledge retrieval systems

The entire intelligence emerges from one concept:

"Map reality into a vector space and search inside it."

--------------------------------------------------

### Author

Kendall Chinchilla Araya  
Systems Engineer  
AI Engineer in training  
Costa Rica 🇨🇷  

2026


