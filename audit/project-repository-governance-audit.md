# Original Project Repository Governance Audit

**Scope:** 19 approved independent source repositories in the portfolio clone plan. Forks, protected course work, deferred projects, and NOORIX-AI contribution-only work are not included in this independent-project matrix.

**Method:** Read-only GitHub repository metadata and root-directory listing. This records whether policy files are present at the repository root; it does not certify the legal validity of a license or the quality of policy content.

## Repository status

All 19 repositories listed below currently report `fork: false` through GitHub repository metadata. This confirms GitHub does not mark these selected repositories as forks; ownership and authorship claims still remain subject to actual project history and attribution.

| Repository | GitHub license metadata | Root LICENSE file | SECURITY.md | CONTRIBUTING.md | Notes |
|---|---|---:|---:|---:|---|
| `python_programming` | No license detected | No | No | No | Add license only after confirming content ownership and third-party material |
| `chatbot` | Apache-2.0 | Yes | No | No | Review webhook/authentication security guidance |
| `AI-Sales-Outreach-Agent-Make` | MIT | Yes | No | No | Verify license content and Make scenario redistribution rights |
| `Galaxy-Classification-SDSS-ML` | No license detected | No | No | No | Document dataset/source attribution and model limitations |
| `quantum_star_simulation` | No license detected | No | No | No | Verify code, Qiskit examples and scientific attribution before licensing |
| `Exoplanet-Detection-DeepLearning.` | No license detected | No | No | No | Verify dataset provenance and model/code ownership |
| `simple_ai_chatbot` | MIT | Yes | No | No | Verify license file text |
| `tech-stack-recommender` | MIT | Yes | No | No | Verify license file text |
| `Iris-Classification-using-KNN-Pipeline` | MIT | Yes | No | No | Verify license file text |
| `smart-vision-assistant-pro` | MIT | Yes | No | No | Review model and dataset licensing separately |
| `edu-opportunities-alert-bot` | MIT | Yes | No | No | Review automation platform terms and session-data handling |
| `taskflow-cli` | MIT | Yes | No | No | Verify license file text |
| `student-performance-eda-feature-engineering` | No license detected | No | No | No | Verify dataset provenance and redistribution rights |
| `bacterial-growth-diffusion-simulator` | MIT | Yes | No | No | Verify license file text and data attribution |
| `loan-approval-logistic-regression` | MIT | Yes | No | No | Review dataset and synthetic-data attribution separately |
| `Python-Core-and-Advanced-Handbook` | MIT | Yes | No | No | Review originality and third-party educational material carefully |
| `phishing-url-detector` | MIT | Yes | No | No | Review safe-use guidance, model/data provenance and false-positive limitations |
| `illi-ai-assistant` | MIT | Yes | Yes | Yes | Only repository in this scan with both root policy files |
| `gyrus-ai-agent` | NOASSERTION | Yes | No | No | LICENSE file exists, but GitHub could not identify a standard SPDX license; inspect file content |

## Summary

- Approved independent repositories checked: **19**
- GitHub metadata reports `fork: false`: **19**
- Root README present: **19**
- Root LICENSE file present: **14**
- No root LICENSE file detected: **5**
- Root SECURITY.md present: **1**
- Root CONTRIBUTING.md present: **1**

## Required documentation work

For each original source repository, review and document:

1. Project-specific README with accurate purpose, features, architecture, setup, usage, screenshots, demos and known limitations.
2. Dependencies and supported runtime versions, using the actual dependency files.
3. Test commands and evidence. Do not claim the portfolio review reran tests unless it did.
4. License text and third-party asset, model, dataset and API terms.
5. Security reporting guidance and safe configuration practices.
6. Contribution instructions, coding/testing expectations and pull-request process.
7. Code of conduct only where the project is ready to support one and its wording is intentionally adopted.

## Important license rule

Do not automatically add MIT to the five repositories with no detected license. First confirm the source code, notebook content, datasets, screenshots, models and third-party examples can legally be distributed under the proposed license. A repository's GitHub `license` metadata is a useful signal, not a complete legal review.

## NOORIX-AI attribution

NOORIX-AI is handled separately as a contribution-only record. It must not be counted among the 19 independent repositories or described as solely authored. Confirm exact contribution scope from commit/PR history and the user's confirmation before publishing detailed claims.

## Safety and source integrity

This audit is read-only. It does not modify any original source repository. Add missing policy files only after their contents are reviewed and approved. Keep credentials, personal profile data, local model files, private configuration and client identifiers out of public documentation.
