# Muhammad Farhan — AI Engineering Portfolio

> AI/ML Student · n8n Workflow Automation Engineer · Junior Researcher & Team Member

A curated portfolio of original work across AI agents, machine learning, n8n automation, Python engineering, and backend development. This repository is the central presentation and documentation layer; each project's original source repository remains its source of truth.

## Featured Independent Projects

These are independent projects and remain in their original repositories. This portfolio provides professional case studies and navigation without copying their source code.

### ILLI AI
An independent AI assistant project.
- Source: [Farhanillahiclass/illi-ai-assistant](https://github.com/Farhanillahiclass/illi-ai-assistant)
- Python package: [illi-ai-professional on PyPI](https://pypi.org/project/illi-ai-professional/)
- Portfolio case study: [ILLI AI](./projects/candidates/illi-ai/README.md)

### Gyrus AI Agent
An independent AI agent project.
- Source: [Farhanillahiclass/gyrus-ai-agent](https://github.com/Farhanillahiclass/gyrus-ai-agent)
- Portfolio case study: [Gyrus AI Agent](./projects/candidates/gyrus-ai-agent/README.md)

## Portfolio Sections

| Area | Index |
|---|---|
| n8n Automation | [All workflow projects](./automation/n8n/projects/README.md) |
| Curated n8n shortlist | [Selected workflows and version decisions](./automation/n8n/portfolio/selected-workflows.md) |
| AI, ML, Python and software projects | [Project catalog](./projects/README.md) |
| Local source clones | [Clone plan](./projects/source-repo-clone-plan.md) · [Clone/sync script](./scripts/clone-source-repos.sh) |
| Project governance | [Ownership, license and policy audit](./audit/project-repository-governance-audit.md) |
| Workflow security and release checks | [Consolidated n8n audit](./automation/n8n/audits/consolidated-backup-release-readiness.md) |
| Screenshots and external demos | [Evidence index](./evidence/screenshots/README.md) · [Video/social references](./evidence/external-references/README.md) |

## NOORIX-AI Contribution

[NOORIX-AI](https://github.com/Farhanillahiclass/NOORIX-AI) is represented only as a contribution/collaboration, not as a wholly independent project. See the [contribution record](./projects/candidates/noorix-ai/README.md).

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
├── projects/
│   ├── candidates/         # Individual project case studies
│   └── source-repo-clone-plan.md
├── evidence/
│   ├── screenshots/
│   └── external-references/
├── audit/
└── scripts/
```

## Project Integrity & Safety

- Independent projects are showcased with dedicated case studies; original source repositories remain separate and authoritative.
- NOORIX-AI is described only as a contribution/collaboration, not as an independently owned project.
- Forked repositories are excluded from this portfolio: no fork cards, case studies, or clone entries.
- Agentic AI Journey is a protected course repository and must not be modified, copied, renamed, archived, deleted, or have its visibility changed.
- Python Ka Chilla and CIVID are excluded; FlowForge-AI and AutoLoom-AI are deferred.
- Never publish credentials, API keys, tokens, private webhook URLs, personal data, private chat IDs, or client account identifiers.
- A static JSON review or screenshot is not proof that every workflow branch runs or is production-ready.
- Do not claim a license unless the original repository contains a verifiable license. Record missing license/security/contribution policies honestly.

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

*Portfolio documentation is being expanded in evidence-backed stages. Project cards and case studies are created only for original projects or clearly attributed contributions.*
