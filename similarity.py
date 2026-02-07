# similarity.py – Geometric Similarity Engine
# This module defines how semantic similarity is computed between vectors.
# It uses cosine similarity to measure how close two vectors are in direction.

import numpy as np

def cosine(A, B):
    """
    Computes the cosine similarity between two vectors.

    Formula:
        cos(A, B) = (A · B) / (||A|| * ||B||)

    Returns:
        A value between -1 and 1:
        - 1   → vectors point in the same direction (identical meaning)
        - 0   → vectors are orthogonal (no relation)
        - -1  → vectors point in opposite directions
    """
    if np.linalg.norm(A) == 0 or np.linalg.norm(B) == 0:
        return 0
    return np.dot(A, B) / (np.linalg.norm(A) * np.linalg.norm(B))



"""
What does this actually mean? (not just the formula)

1. Dot product  
   Measures how much two vectors point in the same direction.

2. Norm  
   Removes the effect of magnitude (length).

3. Division  
   Makes only the angle matter, not the scale.
"""

# Engineering intuition:
# - The dot product captures directional alignment.
# - The norm removes the influence of vector size.
# - The division normalizes the score.
#
# This allows us to compare semantic meaning instead of raw magnitude.
# In a semantic system, only direction (meaning) matters, not length.
