# n8n Workflow Intake

Place new workflow submissions here before review and publication.

## Submission layout
```text
INBOX/
└── <workflow-slug>/
    ├── workflow.json
    ├── intake.md
    └── screenshots/   # optional, sanitized screenshots only
```

## intake.md template
```markdown
# Workflow name

## Purpose
What problem does this workflow solve?

## Trigger
What starts the workflow?

## Services and nodes
List external services, important nodes and community nodes.

## Required permissions
List required scopes and accounts. Never include credentials.

## Setup
Explain credential and environment configuration using placeholders.

## Testing
State whether it was structurally checked, tested with dummy data, or not tested.

## Limitations
List manual steps, rate limits and known failure cases.

## Publication permission
Confirm that you have permission to publish the workflow and included assets.
```

## Safety gate
Do not submit API keys, passwords, tokens, private webhook URLs, private customer records or confidential payloads. Remove secrets before placing files here.

Follow the [publishing guide](../../../docs/N8N-WORKFLOW-PUBLISHING.md). Files in this INBOX are drafts, not published workflows.
