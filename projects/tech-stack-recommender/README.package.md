# Tech Stack Recommender

A content-based recommendation engine that compares a user's skills with technology and job-role skill tags, then ranks the closest matches.

The project implements TF-IDF weighting and cosine similarity using the Python standard library rather than relying on a machine-learning library for the recommendation calculation.

## How it works

1. Loads role and skill-tag records from `data/raw_skills.csv`.
2. Builds a shared vocabulary from user skills and role skill tags.
3. Applies TF-IDF weighting to reduce the influence of common terms.
4. Calculates cosine similarity between the user-skill vector and each role vector.
5. Sorts the roles by similarity and returns the top recommendations.

A similarity percentage is a measure of text/skill-tag alignment within this dataset. It is **not** a probability of getting a job, a hiring score, or a guarantee that a role is suitable.

## Requirements

- Python 3.9 or newer.
- Build tooling: `setuptools>=68` is declared in `pyproject.toml`.
- No third-party runtime dependencies are required by the recommendation engine.

## Installation

From the extracted project root:

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Git Bash**
```bash
source .venv/Scripts/activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the package in editable mode:

```bash
python -m pip install -e .
```

## Use the command-line interface

After installation:

```bash
tech-stack-recommender --skills "python, machine learning, tensorflow"
```

You can also start the CLI module:

```bash
python -m tech_stack_recommender.cli
```

## Use the Python API

```python
from tech_stack_recommender import TechStackRecommender

engine = TechStackRecommender.from_csv("data/raw_skills.csv")
results = engine.recommend(["javascript", "react", "css"])

for result in results:
    print(result.role, result.match_percent)
```

## Run the bundled example

```bash
python examples/demo.py
```

## Run the tests

```bash
python -m unittest discover tests
```

The test suite covers similarity edge cases, dataset loading, ranking, multi-word skill tokenization, and minimum-skills validation.

## Project structure

```text
tech-stack-recommender/
├── src/
│   └── tech_stack_recommender/
│       ├── __init__.py
│       ├── recommender.py
│       └── cli.py
├── data/
│   └── raw_skills.csv
├── tests/
│   └── test_recommender.py
├── examples/
│   └── demo.py
├── pyproject.toml
├── requirements.txt
└── LICENSE
```

## Limitations

- Recommendations depend on the roles and skill tags in the supplied CSV dataset.
- Unrecognized skills may contribute little or nothing to a match.
- Similarity scores should be interpreted as relative ranking signals, not career advice or employment predictions.
- The project does not use interaction history or collaborative filtering.

## License

MIT License — see `LICENSE`.
