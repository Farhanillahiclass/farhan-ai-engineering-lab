# n8n Automation Portfolio

A curated collection of n8n workflows with individual JSON downloads, setup notes, security reviews and evidence guidance.

## Start here

- [All workflow cards, individual JSON downloads and n8n Cloud links](./projects/README.md)
- [Curated workflow selection and duplicate decisions](./portfolio/selected-workflows.md)
- [Workflow release bundle notes](./JSON-RELEASE-BUNDLE.md)
- [Consolidated backup and release-readiness audit](./audits/consolidated-backup-release-readiness.md)
- [Workflow-specific static reviews](./reviews/)
- [RSS Lead Monitor V6 hardening guide](./security/rss-lead-monitor-v6-hardening.md)

## Download and import

Every selected workflow folder contains a workflow JSON export and a dedicated README. Use the **Download Workflow JSON** button on the project page to download one workflow only. Then open [official n8n Cloud](https://app.n8n.cloud/register), create or sign in to a workspace, import the JSON, connect your own credentials and review all nodes before testing.

A downloaded JSON does not include private credentials and does not automatically activate a workflow. Use a separate test workspace and synthetic data.

## Evidence and testing policy

- A parsed JSON file or connected canvas is not proof of successful execution.
- A successful execution screenshot proves only the run shown.
- Never publish API keys, bot tokens, OAuth data, private chat IDs, personal email addresses, client sheet IDs, private webhook URLs, CVs, student records or CRM personal data.
- Use n8n Credentials and environment variables for secrets.
- Do not claim production readiness without a documented test plan and evidence for the relevant branches.

## Local validation

GitHub Actions are not required for this portfolio's current validation process. Use local JSON parsing and structural checks, then perform import and runtime tests in a separate n8n workspace.
