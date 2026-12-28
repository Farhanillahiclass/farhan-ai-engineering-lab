"""Programmatic usage example for the Tech Stack Recommender."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tech_stack_recommender import TechStackRecommender  # noqa: E402

DATASET = Path(__file__).resolve().parents[1] / "data" / "raw_skills.csv"

SAMPLE_PROFILES = [
    ["python", "machine learning", "tensorflow"],
    ["javascript", "react", "css"],
    ["java", "kotlin", "android"],
    ["solidity", "blockchain", "javascript"],
    ["sql", "databases", "postgresql"],
]


def main() -> None:
    engine = TechStackRecommender.from_csv(DATASET)

    for skills in SAMPLE_PROFILES:
        print(f"Skills: {', '.join(skills)}")
        for rec in engine.recommend(skills, top_n=3):
            print(f"   {rec.role:<28} {rec.match_percent}%")
        print()


if __name__ == "__main__":
    main()
