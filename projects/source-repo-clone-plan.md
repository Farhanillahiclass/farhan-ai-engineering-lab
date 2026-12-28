# Source Repository Clone Plan

This portfolio uses a sibling `source-repos/` directory for full local clones. The clones preserve each repository's own Git history and remain separate from the portfolio repository.

## Clone candidates

The automated script targets these 18 repositories:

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
- `pakistani-punjabi-blindspot` (retain fork attribution)

## Included independent flagship projects

- `illi-ai-assistant` — user's independent project; clone and document without modifying its original repository.
- `gyrus-ai-agent` — user's independent project; clone and document without modifying its original repository.

## Deliberate exclusions

- `illi-ai-assistant` and `gyrus-ai-agent` — independent showcase links only; never clone or copy into this workspace.
- `NOORIX-AI` and `agentic-ai-journey` — protected repositories.
- `CIVID-Civilian-Impact-Verified-Incident-Dataset` — excluded.
- `FlowForge-AI` and `AutoLoom-AI` — deferred from this clone/review batch.
- Portfolio repository itself and profile repository are not source projects.

## Safety behavior

- Existing Git clones are fetched and fast-forwarded only.
- Local divergence or uncommitted changes can cause an update to stop; the script does not reset or stash.
- Existing non-Git folders are skipped for manual inspection.
- No source repo is deleted, renamed, archived, made public/private, or copied into the portfolio.
- The script writes a log to `audit/source-repo-sync.log`.

## Run

From Git Bash:

```bash
bash "/d/Farhan-Portfolio-Workspace/portfolio-repo/scripts/clone-source-repos.sh"
```

After cloning, inspect each source repository and prepare its portfolio case page from actual code, tests, license and documentation. Do not invent features or claim tests passed without running them.
