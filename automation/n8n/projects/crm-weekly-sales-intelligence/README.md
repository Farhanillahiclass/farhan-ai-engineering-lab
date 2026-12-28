# CRM Weekly Sales Intelligence & Digest

CRM pipeline reporting, stage summaries, forecast-oriented metrics and scheduled digest delivery.

## Workflow details
- Source snapshot: reviewed n8n backup archive
- Node count: 20
- Release status: documentation package created; importable JSON is withheld until the sanitized export is verified and its configuration is documented.

## What this project demonstrates
- Workflow orchestration and integration design
- Data transformation and routing
- External service integration
- Error handling and operational visibility where implemented

## Setup
1. Import only a reviewed, sanitized workflow export when it is added to this folder.
2. Recreate credentials inside your own n8n instance.
3. Replace account-specific IDs, URLs and destinations with your own test configuration.
4. Test with synthetic data in a separate workspace.
5. Verify each branch and error path before enabling schedules or live triggers.

## Project-specific notes
Selected archive export. Remove CRM identifiers and use synthetic records in demos.

## Repository layout
- `README.md` — project overview and setup summary
- `docs/setup.md` — configuration checklist
- `screenshots/` — visual evidence, after privacy review

## Validation
Static archive review only. This page does not claim that the workflow was successfully imported, fully executed, or production-ready.
