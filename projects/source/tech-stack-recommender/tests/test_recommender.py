"""Unit tests for the Tech Stack Recommender engine."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tech_stack_recommender.recommender import (  # noqa: E402
    TechStackRecommender,
    TooFewSkillsError,
    cosine_similarity,
)

DATASET_PATH = Path(__file__).resolve().parents[1] / "data" / "raw_skills.csv"


class CosineSimilarityTests(unittest.TestCase):
    def test_identical_vectors_score_one(self):
        self.assertAlmostEqual(cosine_similarity([1, 2, 3], [1, 2, 3]), 1.0)

    def test_orthogonal_vectors_score_zero(self):
        self.assertAlmostEqual(cosine_similarity([1, 0], [0, 1]), 0.0)

    def test_zero_vector_does_not_raise(self):
        self.assertEqual(cosine_similarity([0, 0, 0], [1, 2, 3]), 0.0)


class TechStackRecommenderTests(unittest.TestCase):
    def setUp(self):
        self.engine = TechStackRecommender.from_csv(DATASET_PATH)

    def test_loads_all_roles(self):
        self.assertGreater(len(self.engine.roles), 0)
        self.assertIn("Data Scientist", self.engine.roles)

    def test_returns_requested_number_of_results(self):
        results = self.engine.recommend(["python", "sql", "pandas"], top_n=3)
        self.assertEqual(len(results), 3)

    def test_results_are_sorted_descending(self):
        results = self.engine.recommend(["java", "kotlin", "android"])
        scores = [r.score for r in results]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_relevant_match_ranks_first(self):
        results = self.engine.recommend(["solidity", "blockchain", "smart contracts"])
        self.assertEqual(results[0].role, "Blockchain Developer")

    def test_multi_word_skill_is_tokenized(self):
        results = self.engine.recommend(["python", "cloud computing", "automation"])
        top_roles = [r.role for r in results]
        self.assertIn("Cloud Architect", top_roles)

    def test_raises_on_too_few_skills(self):
        with self.assertRaises(TooFewSkillsError):
            self.engine.recommend(["python", "sql"])

    def test_min_skills_check_can_be_disabled(self):
        results = self.engine.recommend(["python"], min_skills=0)
        self.assertTrue(results)

    def test_match_percent_is_zero_to_hundred(self):
        results = self.engine.recommend(["python", "sql", "pandas"])
        for r in results:
            self.assertGreaterEqual(r.match_percent, 0)
            self.assertLessEqual(r.match_percent, 100)


if __name__ == "__main__":
    unittest.main()
