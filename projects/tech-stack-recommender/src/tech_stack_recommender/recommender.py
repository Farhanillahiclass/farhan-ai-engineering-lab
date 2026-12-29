"""
Core recommendation engine.

Implements Content-Based Filtering via TF-IDF vectorization and Cosine
Similarity, built from first principles (no external ML dependencies).

Pipeline
--------
1. Ingestion  - load job roles and capture the user's skill profile
2. Scoring    - vectorize everything with TF-IDF, score with cosine similarity
3. Sorting    - rank items by descending similarity score
4. Filtering  - truncate to the top-N results to avoid choice overload
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Sequence, Tuple

DEFAULT_TOP_N = 3
MIN_USER_SKILLS = 3


@dataclass(frozen=True)
class JobRole:
    """A single recommendable item: a job role and its associated skill tags."""

    name: str
    tags: Tuple[str, ...]


@dataclass(frozen=True)
class Recommendation:
    """A single scored result returned to the caller."""

    role: str
    score: float

    @property
    def match_percent(self) -> float:
        """Cosine similarity expressed as a 0-100 match percentage."""
        return round(self.score * 100, 1)


class TooFewSkillsError(ValueError):
    """Raised when a user profile does not meet the minimum skill count."""


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def load_dataset(path: str | Path) -> List[JobRole]:
    """Load job roles and their skill tags from a CSV file.

    The CSV must contain two columns: ``job_role`` and ``skills``, where
    ``skills`` is a whitespace-separated string of lowercase skill tokens.
    """
    path = Path(path)
    roles: List[JobRole] = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["job_role"].strip()
            tags = tuple(row["skills"].strip().lower().split())
            roles.append(JobRole(name=name, tags=tags))
    return roles


def _tokenize(skills: Iterable[str]) -> List[str]:
    """Split raw (possibly multi-word) skill strings into individual tokens.

    Keeping the same granularity as the dataset's single-word tags avoids
    vocabulary mismatches, e.g. "cloud computing" -> ["cloud", "computing"].
    """
    tokens: List[str] = []
    for skill in skills:
        tokens.extend(skill.strip().lower().split())
    return tokens


# ---------------------------------------------------------------------------
# TF-IDF + Cosine Similarity primitives
# ---------------------------------------------------------------------------

def _build_vocabulary(documents: Sequence[Sequence[str]]) -> List[str]:
    """Build the shared vocabulary space every vector is mapped into."""
    vocab = set()
    for doc in documents:
        vocab.update(doc)
    return sorted(vocab)


def _compute_tf(doc: Sequence[str], vocab: Sequence[str]) -> dict:
    """Term Frequency: how often each vocab term appears in this document."""
    counts = Counter(doc)
    total_terms = len(doc) or 1
    return {term: counts.get(term, 0) / total_terms for term in vocab}


def _compute_idf(documents: Sequence[Sequence[str]], vocab: Sequence[str]) -> dict:
    """Inverse Document Frequency: penalizes terms common across documents,
    rewards terms that are distinctive to a small subset of documents.
    """
    n_docs = len(documents)
    idf = {}
    for term in vocab:
        docs_with_term = sum(1 for doc in documents if term in doc)
        idf[term] = math.log(n_docs / (docs_with_term + 1)) + 1  # +1 smoothing
    return idf


def _tfidf_vector(doc: Sequence[str], vocab: Sequence[str], idf: dict) -> List[float]:
    """Combine TF and IDF into a single weighted vector for one document."""
    tf = _compute_tf(doc, vocab)
    return [tf[term] * idf[term] for term in vocab]


def cosine_similarity(vec_a: Sequence[float], vec_b: Sequence[float]) -> float:
    """Cosine of the angle between two vectors, invariant to magnitude.

    Returns 0.0 for a zero vector (e.g. a cold-start user with no
    recognized skills) instead of raising a division error.
    """
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)


# ---------------------------------------------------------------------------
# Public engine
# ---------------------------------------------------------------------------

class TechStackRecommender:
    """Content-based recommender mapping user skills to job roles.

    Example
    -------
    >>> engine = TechStackRecommender.from_csv("data/raw_skills.csv")
    >>> engine.recommend(["python", "machine learning", "tensorflow"])
    [Recommendation(role='Machine Learning Engineer', score=0.695), ...]
    """

    def __init__(self, roles: Sequence[JobRole]) -> None:
        if not roles:
            raise ValueError("Dataset must contain at least one job role.")
        self._roles = list(roles)

    @classmethod
    def from_csv(cls, path: str | Path) -> "TechStackRecommender":
        """Construct a recommender from a raw_skills.csv-style file."""
        return cls(load_dataset(path))

    @property
    def roles(self) -> List[str]:
        """Names of all job roles known to this engine."""
        return [role.name for role in self._roles]

    def recommend(
        self,
        user_skills: Sequence[str],
        top_n: int = DEFAULT_TOP_N,
        min_skills: int = MIN_USER_SKILLS,
    ) -> List[Recommendation]:
        """Run the full Ingestion -> Scoring -> Sorting -> Filtering pipeline.

        Parameters
        ----------
        user_skills:
            Raw skills provided by the user (e.g. ``["python", "aws"]``).
        top_n:
            Number of top results to return.
        min_skills:
            Minimum number of skills required for a meaningful match.
            Set to 0 to disable the check (e.g. for programmatic use).

        Raises
        ------
        TooFewSkillsError
            If fewer than ``min_skills`` skills are provided.
        """
        if min_skills and len(user_skills) < min_skills:
            raise TooFewSkillsError(
                f"Expected at least {min_skills} skills, got {len(user_skills)}."
            )

        item_docs = [role.tags for role in self._roles]
        user_tokens = _tokenize(user_skills)

        vocab = _build_vocabulary([*item_docs, user_tokens])
        idf = _compute_idf(item_docs, vocab)

        item_vectors = [_tfidf_vector(doc, vocab, idf) for doc in item_docs]
        user_vector = _tfidf_vector(user_tokens, vocab, idf)

        scored = [
            Recommendation(role=role.name, score=cosine_similarity(user_vector, vec))
            for role, vec in zip(self._roles, item_vectors)
        ]

        scored.sort(key=lambda r: r.score, reverse=True)
        return scored[:top_n]
