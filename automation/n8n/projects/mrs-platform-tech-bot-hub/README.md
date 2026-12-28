# MRS Platform Tech — Full Bot Hub & Monitor

MRS website and LMS monitoring, lead tracking, Telegram alerts, callback routing and live page snapshots.

## Workflow details

- Source: selected original 18-node workflow from the reviewed n8n backup archive.
- Node count: 18.
- Release status: sanitized public workflow export.
- Public export status: inactive (`active: false`).

## What this project demonstrates

- Workflow orchestration and integration design.
- Data transformation and routing.
- Website and LMS monitoring.
- Telegram alerts, callback handling and live page snapshots.

## Setup

1. Download the ZIP package and extract `workflow.json`.
2. Import the JSON into your own n8n workspace.
3. Recreate required credentials inside your own n8n instance.
4. Replace account-specific IDs, URLs, tables and destinations.
5. Review every node and expression.
6. Test with synthetic data in a separate workspace before activation.

## Project-specific notes

The selected public workflow is the original 18-node baseline. An incomplete 21-node extension containing an unconnected Gemini Lead Analyst node is retained separately as a local review backup and is not included in the public package.

## Repository layout

- `workflow.json` — reviewed 18-node workflow export.
- `README.md` — project overview and setup summary.
- `docs/setup.md` — configuration checklist.
- `screenshots/` — evidence, subject to privacy review.

## Validation

Static JSON and archive review only. This does not claim successful import, live execution, or production readiness.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download mrs-platform-tech-bot-hub.zip](../../../../downloads/n8n-workflows/mrs-platform-tech-bot-hub.zip)

Configure credentials securely in your own n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->
