
"""  embeddings.py – The Brain of the System

This module defines how raw text is transformed into numerical vectors.
It represents the **core cognitive component** of the semantic search engine.

In other words:
Text → Vector (Embedding)
This file determines how the system "perceives" meaning.
---

Purpose?

The goal of this module is to map human language into a vector space,
where semantic relationships can be measured using geometry.

Each text input is converted into a fixed-size numerical vector
that represents its conceptual meaning.


How It Works?

The function `embed(text)` applies simple rule-based logic
to assign coordinates in a 3-dimensional semantic space.

Each dimension represents an implicit semantic axis:

- Dimension 1: General AI concepts
- Dimension 2: Learning / statistical concepts
- Dimension 3: Architecture / neural structures

The values are manually designed to simulate how real embedding models
organize meaning in high-dimensional spaces.
"""     

import numpy as np

def embed(text):
    text = text.lower()

    if "artificial" in text or "ai" in text:
        return np.array([1.0, 0.8, 0.2])
    if "machine" in text or "learning" in text:
        return np.array([0.9, 1.0, 0.3])
    if "neural" in text or "network" in text:
        return np.array([0.8, 0.7, 1.0])
    if "cosine" in text:
        return np.array([0.2, 0.9, 0.8])
    if "vector" in text or "space" in text:
        return np.array([0.3, 0.8, 0.9])
    if "embedding" in text:
        return np.array([0.9, 0.4, 0.7])
    return np.array([0.0, 0.0, 0.0])