"""Command-line interface for the Tech Stack Recommender."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .recommender import MIN_USER_SKILLS, TechStackRecommender, TooFewSkillsError

DEFAULT_DATASET = Path(__file__).resolve().parents[2] / "data" / "raw_skills.csv"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tech-stack-recommender",
        description="Recommend the best-matching job roles for a set of skills.",
    )
    parser.add_argument(
        "-s",
        "--skills",
        help="Comma-separated skills, e.g. 'python,cloud computing,automation'. "
        "If omitted, you'll be prompted interactively.",
    )
    parser.add_argument(
        "-n",
        "--top",
        type=int,
        default=3,
        help="Number of recommendations to return (default: 3).",
    )
    parser.add_argument(
        "-d",
        "--dataset",
        default=str(DEFAULT_DATASET),
        help="Path to a raw_skills.csv-style dataset.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.skills:
        skills = [s.strip() for s in args.skills.split(",") if s.strip()]
    else:
        print("=" * 55)
        print(" DecodeLabs AI Engineer - Tech Stack Recommender")
        print("=" * 55)
        print(f"Enter at least {MIN_USER_SKILLS} skills (comma-separated).")
        print("Example: python, cloud computing, automation\n")
        raw = input("Your skills: ").strip()
        skills = [s.strip() for s in raw.split(",") if s.strip()]

    try:
        engine = TechStackRecommender.from_csv(args.dataset)
        results = engine.recommend(skills, top_n=args.top)
    except TooFewSkillsError as exc:
        print(f"\n⚠ {exc}")
        return 1
    except FileNotFoundError:
        print(f"\n⚠ Dataset not found: {args.dataset}")
        return 1

    print("\nTop Recommended Career Paths:\n")
    for rank, rec in enumerate(results, start=1):
        print(f"  {rank}. {rec.role:<28} match: {rec.match_percent}%")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
