# Tech Stack Recommender

A content-based recommendation engine that maps a list of skills to matching job roles using TF-IDF weighting and cosine similarity implemented with the Python standard library.

**Original source:** [Farhanillahiclass/tech-stack-recommender](https://github.com/Farhanillahiclass/tech-stack-recommender)  
**License:** MIT (source repository)  
**Runtime dependencies:** Python standard library  
**Source review:** Static review of README, recommendation engine, CLI, tests and package metadata.

## Architecture

- `recommender.py`: CSV ingestion, tokenization, vocabulary construction, TF-IDF vectors, cosine similarity and ranked recommendations.
- `cli.py`: command-line interface and interactive prompt.
- `data/raw_skills.csv`: role-to-skill dataset.
- `tests/test_recommender.py`: unit tests for similarity, ranking, tokenization and validation.
- `pyproject.toml`: package metadata and CLI entry point.

## Strengths

- Clear ingestion → scoring → sorting → filtering pipeline.
- TF-IDF and cosine similarity are implemented transparently without an ML framework.
- Handles zero vectors safely.
- Tests include ranking, orthogonal/identical vectors, multi-word skill tokenization and minimum input length.
- Package has a CLI entry point and MIT license.

## Findings to fix or clarify

1. **Match score wording:** cosine similarity percentage is a similarity score, not a probability, guarantee of employability or verified job-match percentage. Label it “similarity” in output and docs.
2. **IDF formula:** the current smoothing formula is a custom variant. Explain the exact formula rather than presenting it as the only standard TF-IDF convention.
3. **Unknown skills:** user-only vocabulary terms receive weights but do not occur in role vectors. They add no positive overlap and can lower similarity through vector magnitude. Consider filtering unknown terms or reporting them separately.
4. **Input validation:** validate `top_n` (non-negative/positive as intended), empty role names, malformed CSV rows and vector lengths.
5. **Tokenization:** splitting every skill phrase into separate words can create false matches (for example, shared generic words across different multi-word skills). Consider phrase normalization or a controlled synonym map.
6. **Dataset provenance:** document where the role/skill tags came from, when they were collected, and what limitations they have.

## Validation status

- [x] Source structure and core algorithm statically reviewed.
- [x] MIT license present in source repository.
- [ ] Run the unit tests in a clean local environment.
- [ ] Reproduce sample recommendations from the bundled dataset.
- [ ] Review dataset provenance and revise “match percentage” wording.

This is a static source review, not a runtime test or validated career assessment. The original repository remains authoritative; no source code has been copied or changed.
