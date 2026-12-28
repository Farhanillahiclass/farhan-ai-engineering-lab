# Source Repository Clone Plan

This portfolio uses a sibling `source-repos/` directory for full local clones. Clones preserve each original repository's Git history and remain separate from the portfolio repository.

## Approved independent project clones

The automated script targets the following original projects:

- `python_programming`
- `chatbot`
- `AI-Sales-Outreach-Agent-Make`
- `Galaxy-Classification-SDSS-ML`
- `quantum_star_simulation`
- `Exoplanet-Detection-DeepLearning.` (local folder is normalized without the trailing dot for Windows compatibility)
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
- `illi-ai-assistant`
- `gyrus-ai-agent`

## Contribution-only project

- `NOORIX-AI` is not presented as a wholly independent project. The portfolio may document only the user's actual contribution, with details added after checking the relevant contribution history and scope. It is not part of the independent-project clone batch.

## Deliberate exclusions

- All forked repositories — no portfolio cards, case studies, or source clones.
- `agentic-ai-journey` — protected course repository.
- `python-ka-chilla-2024` and `CIVID-Civilian-Impact-Verified-Incident-Dataset` — excluded.
- `FlowForge-AI` and `AutoLoom-AI` — deferred from this clone/review batch.
- Portfolio repository itself and profile repository are not source projects.

## Safety behavior

- Existing Git clones are fetched and fast-forwarded only.
- Local divergence or uncommitted changes can cause an update to stop; the script does not reset or stash.
- Existing non-Git folders are skipped for manual inspection.
- No source repository is deleted, renamed, archived, made public/private, or copied into the portfolio.
- The script writes a log to `audit/source-repo-sync.log`.

## Run

From Git Bash:

```bash
bash "/d/Farhan-Portfolio-Workspace/portfolio-repo/scripts/clone-source-repos.sh"
```

After cloning, inspect each source repository and prepare its portfolio case page from actual code, tests, license and documentation. Do not invent features or claim tests passed without running them.
