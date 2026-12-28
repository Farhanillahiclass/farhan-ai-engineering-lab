"""
Tech Stack Recommender
=======================

A content-based recommendation engine that maps raw user skills to the
most relevant job roles / tech stacks, using TF-IDF feature weighting
and Cosine Similarity implemented from first principles.
"""

from .recommender import (
    Recommendation,
    TechStackRecommender,
    load_dataset,
)

__version__ = "1.0.0"
__all__ = ["Recommendation", "TechStackRecommender", "load_dataset"]
