# Muhammad Farhan — AI Engineering Portfolio

> AI/ML Student · n8n Workflow Automation Engineer · Junior Researcher & Team Member

A curated portfolio of practical work across AI agents, machine learning, n8n automation, Python engineering, and backend development. This repository is the index and documentation layer; original source repositories remain authoritative unless a project is explicitly approved for migration.

## Featured Independent Projects

These projects remain in their own original repositories and are showcased here by reference only.

### ILLI AI
An independent AI assistant project.
- Source: [Farhanillahiclass/illi-ai-assistant](https://github.com/Farhanillahiclass/illi-ai-assistant)
- Python package: [illi-ai-professional on PyPI](https://pypi.org/project/illi-ai-professional/)

### Gyrus AI Agent
An independent AI agent project.
- Source: [Farhanillahiclass/gyrus-ai-agent](https://github.com/Farhanillahiclass/gyrus-ai-agent)

## Portfolio Sections

| Area | Index |
|---|---|
| n8n Automation | [All workflow projects](./automation/n8n/projects/README.md) |
| Curated n8n shortlist | [Selected workflows and version decisions](./automation/n8n/portfolio/selected-workflows.md) |
| Other AI, ML, Python and software projects | [Project catalog](./projects/README.md) |
| Local source clones | [Clone plan](./projects/source-repo-clone-plan.md) · [Clone/sync script](./scripts/clone-source-repos.sh) |
| Workflow security and release checks | [Consolidated n8n audit](./automation/n8n/audits/consolidated-backup-release-readiness.md) |
| Screenshots and external demos | [Evidence index](./evidence/screenshots/README.md) · [Video/social references](./evidence/external-references/README.md) |

## Project Catalog

The [project catalog](./projects/README.md) records the selected source repositories, independent projects, candidate projects awaiting review, protected repositories, and excluded work. Listing a candidate does not imply its code has been migrated or fully audited.

## About

I am building practical skills in AI/ML, Python, workflow automation, and backend development. My focus is on useful systems, reliable integrations, clear documentation, and evidence-backed project work.

## Connect

- GitHub: [Farhanillahiclass](https://github.com/Farhanillahiclass)
- LinkedIn: [Muhammad Farhan](https://www.linkedin.com/in/muhammadfarhanmrs/)
- MRS Team: [MRS Platform](https://mrsplatform.tech/team/muhammad-farhan/)
- YouTube: [Farhan MRS Developer](https://www.youtube.com/@FarhanMRSDeveloper)

## Repository Structure

```text
farhan-ai-engineering-portfolio/
├── automation/
│   └── n8n/
│       ├── projects/       # Per-workflow README, setup and evidence folders
│       ├── archive/        # Duplicate, helper and empty-export decisions
│       ├── reviews/        # Workflow-specific static reviews
│       ├── audits/         # Consolidated source and release audits
│       ├── security/       # Security hardening notes
│       └── portfolio/      # Selected workflow index and covers
├── projects/               # Cross-repository project catalog and case studies
│   └── candidates/          # Individual project README files
├── evidence/
│   ├── screenshots/
│   └── external-references/
├── audit/
└── scripts/
```

## Project Integrity & Safety

- ILLI AI and Gyrus AI Agent remain independent projects in their original repositories.
- NOORIX-AI and agentic-ai-journey are protected and must not be modified, copied, renamed, archived, deleted, or have their visibility changed.
- CIVID is excluded from this portfolio.
- The Pakistani Punjabi Blindspot fork is retained with its source relationship.
- Original n8n backups are not modified. Duplicate versions are documented, not destructively removed.
- Never publish credentials, API keys, tokens, private webhook URLs, personal data, private chat IDs, or client account identifiers.
- A static JSON review or screenshot is not proof that every workflow branch runs or is production-ready.

## Local Sync and Source Clones

Update the portfolio repository safely from Git Bash:

```bash
git pull --ff-only origin main
```

Clone/update the approved original project repositories into the sibling `source-repos/` folder:

```bash
bash scripts/clone-source-repos.sh
```

The clone script preserves each original Git history, skips protected and excluded repositories, fast-forward updates existing clones only, and never resets or deletes local work. See the [clone plan](./projects/source-repo-clone-plan.md) before running it.

---

*Portfolio documentation is being expanded in evidence-backed stages. Each project is promoted only after its source, license, privacy, tests and demo claims are reviewed.*
