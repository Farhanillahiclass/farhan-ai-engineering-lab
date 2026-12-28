# Complete-Source Migration Plan

## Goal

Build one professional, shareable GitHub portfolio that preserves the complete relevant source trees of selected original independent projects, alongside professional project cards, READMEs, screenshots and supporting documentation.

The sibling `source-repos/` directory is a temporary staging workspace. The final portfolio source copies will live under `projects/source/`.

## Showcase-only projects — do not clone or copy

These two independent projects remain in their original GitHub repositories. The portfolio contains only their professional case-study README/card and links.

- ILLI AI — https://github.com/Farhanillahiclass/illi-ai-assistant
- Gyrus AI Agent — https://github.com/Farhanillahiclass/gyrus-ai-agent

Do not delete, rename, overwrite, migrate, or modify either original repository as part of this portfolio work.

## Approved complete-source migration batch

The following selected original projects are staged for complete-source migration:

- `python_programming`
- `chatbot`
- `AI-Sales-Outreach-Agent-Make`
- `Galaxy-Classification-SDSS-ML`
- `quantum_star_simulation`
- `Exoplanet-Detection-DeepLearning.` (local folder normalized without trailing dot on Windows)
- `simple_ai_chatbot`
- `tech-stack-recommender`
- `Iris-Classification-using-KNN-Pipeline`
- `smart-vision-assistant-pro`
- `edu-opportunities-alert-bot`
- `taskflow-cli`
- `student-performance-eda-feature-engineering`
- `bacterial-growth-diffusion-simulator`
- `loan-approval-logistic-regression`
- `Python-Core-and-Advanced-Handbook`
- `phishing-url-detector`

The migration should preserve relevant source code, notebooks, tests, datasets where licensing/privacy permits, configuration examples, documentation, existing screenshots, assets and project-specific license files. Preserve original Git history separately in backups or another verified method; do not nest multiple active `.git` repositories inside the portfolio without an explicit design decision.

## Contribution-only project

- `NOORIX-AI` is not presented as a wholly independent project. The portfolio may document only the user's actual contribution after checking contribution history and scope. It is not part of the complete-source migration batch.

## Deliberate exclusions

- All forked repositories — no portfolio cards, case studies, source copies or clone entries.
- `agentic-ai-journey` — protected course repository.
- `python-ka-chilla-2024` and `CIVID-Civilian-Impact-Verified-Incident-Dataset` — excluded.
- `FlowForge-AI` and `AutoLoom-AI` — deferred until explicitly re-approved.
- Portfolio repository itself and profile repository are not source projects.

## Migration rules

1. Stage only the 17 approved repositories using the clone script.
2. Inventory each source tree before copying; record file counts, sizes, branches, latest commit and Git LFS usage.
3. Review for secrets, personal data, private profile/session files, credentials, tokens and private URLs. Never publish those.
4. Check license terms for the project and bundled datasets/models/assets. Do not invent or silently replace licenses.
5. Preserve source README and existing documentation unless a separate portfolio README is added; do not destroy original project documentation.
6. Copy existing screenshots and assets where suitable; preserve their relative context and attribution.
7. Include dependencies, tests and setup files. Record tests as user-confirmed or independently rerun, distinguishing the two.
8. Preserve original Git history in a verified backup before any future deletion of source repositories.
9. Validate all internal links, images, notebook assets, file references and project setup instructions after migration.
10. Obtain the user's explicit final approval before deleting or changing visibility of any original repository.

## Safety behavior of the staging script

- Existing Git clones are fetched and fast-forwarded only.
- Local divergence or uncommitted changes can cause an update to stop; the script does not reset or stash.
- Existing non-Git folders are skipped for manual inspection.
- No source repository is deleted, renamed, archived, made public/private, or copied automatically into the portfolio.
- ILLI AI and Gyrus AI Agent are intentionally excluded from this clone batch.

## Run

From Git Bash:

```bash
bash "/d/Farhan-Portfolio-Workspace/portfolio-repo/scripts/clone-source-repos.sh"
```

After staging, first run the migration preflight in dry-run mode:\n\n```bash\nbash scripts/migrate-source-repos.sh\n```\n\nReview `audit/source-migration-preflight.txt`, resolve every sensitive-file flag and destination conflict, and verify the 17 source clones. Only then run the explicit copy operation:\n\n```bash\nbash scripts/migrate-source-repos.sh --apply\n```\n\nThe script creates Git history bundles outside the portfolio and copies working trees without their nested `.git` folders. It does not delete or modify originals. Do not claim the complete-source migration is finished until all selected files, history backups, license/privacy checks and internal links have been verified.
