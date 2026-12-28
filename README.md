# Muhammad Farhan — AI Engineering Portfolio

> AI/ML Student · n8n Workflow Automation Engineer · Junior Researcher & Team Member

A consolidated, shareable portfolio of selected original work across AI agents, machine learning, n8n automation, Python engineering, and backend development. The goal is to preserve complete source code and project assets for selected independent projects in this repository, with professional documentation and evidence.

## Featured projects kept in their original repositories

These two projects are showcased here through professional case studies and cards. Their original repositories remain separate and will not be copied into or deleted as part of this portfolio migration.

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
| Source migration plan | [Complete-source migration plan](./projects/source-repo-clone-plan.md) |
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
├── projects/
│   ├── source/             # Complete source trees of selected independent projects
│   ├── candidates/         # Professional project case studies and cards
│   └── source-repo-clone-plan.md
├── automation/
│   └── n8n/
│       ├── projects/       # Per-workflow JSON, README and evidence
│       ├── archive/
│       ├── reviews/
│       ├── audits/
│       ├── security/
│       └── portfolio/
├── contributions/
├── evidence/
│   ├── screenshots/
│   └── external-references/
├── audit/
└── scripts/
```

## Project Integrity & Safety

- Selected independent projects will be migrated with their complete relevant source trees, documentation, tests, notebooks, datasets and existing screenshots, subject to file-size, license, privacy and secret checks.
- ILLI AI and Gyrus AI Agent are independent projects but are intentionally kept in their original repositories; this portfolio contains only their cards/case studies and links.
- NOORIX-AI is described only as a contribution/collaboration, not as an independently owned project.
- Forked repositories are excluded: no fork cards, case studies, source copies or clone entries.
- Agentic AI Journey is a protected course repository and must not be modified, copied, renamed, archived, deleted, or have its visibility changed.
- Python Ka Chilla and CIVID are excluded; FlowForge-AI and AutoLoom-AI are deferred.
- Never publish credentials, API keys, tokens, private webhook URLs, personal data, private chat IDs, or client account identifiers.
- Do not claim a license unless the source repository contains a verifiable license. Record missing license/security/contribution policies honestly.
- Original repositories must not be deleted until migration, Git history/backups, screenshots, documentation, license compatibility and public GitHub content have been checked and the user gives final approval.

## Local Workspace and Sync

The sibling `source-repos/` workspace is used only as a temporary staging area for selected source repositories during review and migration. ILLI AI and Gyrus AI Agent are intentionally not included in this source-copy batch.

Update the portfolio repository safely from Git Bash:

```bash
git pull --ff-only origin main
```

Stage/fetch approved source repositories for review:

```bash
bash scripts/clone-source-repos.sh
```

The staging script preserves source Git history and never resets or deletes local work. It stages only the 17 approved migration projects; ILLI AI and Gyrus AI Agent are excluded because they remain showcase-only. After staging, use the [migration script](./scripts/migrate-source-repos.sh) in dry-run mode, review the report, then explicitly apply the copy. See the [complete-source migration plan](./projects/source-repo-clone-plan.md).

---

*Project cards and case studies are created only for original projects or clearly attributed contributions. Full-source migration is tracked separately from showcase-only projects.*
