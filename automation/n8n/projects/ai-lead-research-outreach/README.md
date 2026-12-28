# AI Lead Research & Outreach

A multi-stage n8n workflow for lead discovery, company research,
outreach drafting, approval, email sending, reply classification
and follow-up management.

## Workflow lanes

- **Lane A — Discover leads:** Scheduled or manual lead discovery,
  Apollo people search, enrichment, deduplication and lead tracking.
- **Lane B — Research and draft:** Company research, service matching,
  AI-assisted drafting and owner review.
- **Lane C — Approved outreach:** Send approved emails and track
  outreach status.
- **Lane D — Reply and follow-up:** Classify incoming replies,
  track lead responses and schedule follow-ups.

## Requirements

Configure your own services and credentials in n8n:

- Apollo
- Claude
- Gmail
- Google Sheets

The workflow export does not include your private credentials.
Reconnect the required accounts after importing.

## Import

1. Download and extract the ZIP.
2. Open your n8n workspace.
3. Import `workflow.json`.
4. Configure credentials and review all node settings.
5. Check spreadsheet IDs, email settings, schedules and expressions.
6. Test with synthetic data in a separate workspace.
7. Activate only after reviewing the workflow.

## Validation status

- Original workflow: 71 nodes.
- Node names and connections preserved in the sanitized copy.
- n8n credential references removed for safe account reassignment.
- Static JSON validation: performed during package creation.
- Live n8n execution: not yet verified.

Review the workflow before using it. This package does not include
private credentials or guarantee successful execution.
