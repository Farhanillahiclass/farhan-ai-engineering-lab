# n8n Automation Portfolio

This directory contains the curated n8n workflow portfolio, per-workflow documentation, archive decisions, security reviews, and evidence instructions.

## Start here

- [All n8n projects and workflow folders](./projects/README.md)
- [Curated workflow selection and duplicate decisions](./portfolio/selected-workflows.md)
- [Sanitized JSON release bundle and static checks](./JSON-RELEASE-BUNDLE.md)
- [Consolidated backup release-readiness audit](./audits/consolidated-backup-release-readiness.md)
- [Workflow review reports](./reviews/)
- [RSS Lead Monitor V6 hardening guide](./security/rss-lead-monitor-v6-hardening.md)
- [External video and LinkedIn references — currently unassigned](../../evidence/external-references/README.md)

## Per-workflow documentation

Every selected workflow has its own folder under `projects/<project-slug>/` with:
- `README.md` — purpose, node count, features, setup summary, project-specific notes and validation status.
- `docs/setup.md` — import and configuration checklist.
- `screenshots/README.md` — evidence naming and privacy requirements.

Duplicate versions, helper workflows, and empty exports have individual archive decision pages under `archive/<workflow-slug>/README.md`. They are not presented as separate featured projects.

## Importable JSON release status

The project documentation is organized, but raw workflow JSON exports are not yet included in these project folders. They must pass a final credential/PII scan, account-specific configuration review, isolated n8n import, and evidence capture before publication. The original ZIP archives remain unchanged.

## Evidence and testing policy

- A parsed JSON file or connected canvas is not proof of successful execution.
- A successful execution screenshot proves only the run shown.
- Never publish API keys, bot tokens, OAuth data, private chat IDs, personal email addresses, client sheet IDs, private webhook URLs, CVs, student records, or CRM personal data.
- Use n8n Credentials and environment variables for secrets.
- Use synthetic data and a separate test workspace.
- Do not claim production readiness without a documented test plan and evidence for the relevant branches.

## Local validation

GitHub Actions are not required for this portfolio's current validation process. Use local JSON parsing and structural checks, then perform import and runtime tests in a separate n8n workspace.
