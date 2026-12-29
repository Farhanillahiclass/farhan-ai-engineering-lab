<p align="center"><a href="./tech-stack-recommender.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download Tech Stack Recommender project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Tech Stack Recommender isometric project banner" width="100%"></p>

# Tech Stack Recommender

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

[![Python](https://img.shields.io/badge/python-3.9%2B-blue)]()
[![License: MIT](https://img.shields.io/badge/license-MIT-green)]()
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/muhammadfarhanmrs)

A content-based recommendation engine that maps a user's raw skills to
the most relevant job roles / tech stacks. Built as **Project 3** of the
DecodeLabs AI Engineering Internship — *AI Recommendation Logic*.

TF-IDF vectorization and cosine similarity are implemented **from first
principles** (pure Python standard library, zero ML dependencies) to
demonstrate the underlying mathematics rather than relying on a library
call.

---

## How it works

The engine follows a strict **Input → Process → Output (IPO)** pipeline:

```
Ingestion → Scoring → Sorting → Filtering
```

| Stage | Description |
|---|---|
| **Ingestion** | Load job roles (`data/raw_skills.csv`) and capture the user's raw skill input (minimum 3 skills required) |
| **Scoring** | Map user + item skills into a shared vocabulary, weight with **TF-IDF**, and score similarity with **Cosine Similarity** |
| **Sorting** | Rank all job roles by descending similarity score |
| **Filtering** | Truncate to the top-N results to prevent choice overload |

### Design decisions

**TF-IDF over binary/Jaccard matching** — binary overlap treats every
skill equally. TF-IDF down-weights generic skills that appear across
many roles (e.g. `python`) and up-weights skills that are distinctive
to fewer roles (e.g. `solidity`), so matches reflect what actually
differentiates a role.

**Cosine similarity over Euclidean distance** — cosine similarity
measures the *angle* between vectors, not their magnitude, so a user
with a short skill list isn't unfairly penalized against a role with
a large tag set. It captures alignment of *direction*, not size.

**Cold-start handling** — a new job role works immediately (content-based
filtering only needs its skill tags, no interaction history). A user
with unrecognized skills produces a zero vector; `cosine_similarity`
returns `0.0` safely instead of dividing by zero.

---

## Project structure

```
tech-stack-recommender/
├── src/
│   └── tech_stack_recommender/
│       ├── __init__.py        # public API
│       ├── recommender.py     # TF-IDF + cosine similarity engine
│       └── cli.py             # command-line interface
├── data/
│   └── raw_skills.csv         # job role -> skill tags dataset
├── tests/
│   └── test_recommender.py    # unit tests
├── examples/
│   └── demo.py                # programmatic usage example
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Installation

```bash
pip install -e .
```

No third-party runtime dependencies — the engine is pure standard library.

---

## Usage

### CLI

```bash
tech-stack-recommender --skills "python, machine learning, tensorflow"
```

```
Top Recommended Career Paths:

  1. Machine Learning Engineer    match: 69.5%
  2. Data Scientist               match: 39.4%
  3. Full Stack Developer         match: 9.0%
```

Or run interactively:

```bash
python -m tech_stack_recommender.cli
```

### Python API

```python
from tech_stack_recommender import TechStackRecommender

engine = TechStackRecommender.from_csv("data/raw_skills.csv")
results = engine.recommend(["javascript", "react", "css"])

for r in results:
    print(r.role, r.match_percent)
# Full Stack Developer 59.1
# Frontend Developer 55.3
# Blockchain Developer 15.7
```

Run the bundled demo covering five sample profiles:

```bash
python examples/demo.py
```

---

## Testing

```bash
python -m unittest discover tests
```

Covers cosine similarity edge cases (identical/orthogonal/zero vectors),
dataset loading, ranking order, multi-word skill tokenization, and the
minimum-skills validation.

---

## Extending this project

- Add a feedback loop where users rate recommendations to refine future scoring
- Swap in a larger, real-world skills/roles dataset
- Add stemming or a synonym map (e.g. `web design` ↔ `frontend development`)
  to reduce vocabulary-mismatch false negatives
- Layer in collaborative filtering once sufficient interaction data exists

---

## Author

**Muhammad Farhan**
AI Engineering Intern @ [DecodeLabs](https://www.decodelabs.tech)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Muhammad%20Farhan-blue?logo=linkedin)](https://www.linkedin.com/in/muhammadfarhanmrs)

## License

MIT — see [LICENSE](LICENSE).


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Tech Stack Recommender architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Tech Stack Recommender modules" width="100%"></p>


## Repository structure (verified)

```text
tech-stack-recommender/
├── src/tech_stack_recommender/  # Recommender engine and CLI
├── data/raw_skills.csv          # Role-to-skill dataset
├── examples/demo.py             # Programmatic examples
├── tests/                       # unittest coverage
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```



## Algorithm details and interpretation

The recommender is a content-based matching engine. It tokenizes user-entered skills and role skill tags, constructs a shared vocabulary, applies TF-IDF weighting, computes cosine similarity and sorts roles by similarity. The documented implementation writes these calculations in Python's standard library rather than depending on a machine-learning package.

| Stage | Input | Output |
|---|---|---|
| Load | data/raw_skills.csv | Role names and skill tags |
| Tokenize | User skills and role skills | Normalized token sets |
| Vectorize | Shared vocabulary | TF-IDF vectors |
| Compare | User vector and role vectors | Cosine similarity scores |
| Rank | Similarity scores | Top-N career/technology suggestions |

The CLI, importable Python API and examples/demo.py provide three ways to use the engine. The README documents unittest coverage for zero/orthogonal/identical vectors, dataset loading, ranking, tokenization and minimum-skill validation.

### Limitations

Recommendations depend on the coverage, freshness and wording of the role-to-skill CSV. Synonyms, spelling variations and missing skills can lower scores. A match percentage is a mathematical similarity score, not a probability of getting a job, an assessment of personal ability or a guarantee that a technology stack is suitable. Review the source dataset and treat results as exploratory guidance.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)