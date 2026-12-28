# n8n Workflow Publishing Guide

Use this process for every future workflow added to the portfolio.

## 1. Intake
Submit new workflows in [automation/n8n/INBOX](../automation/n8n/INBOX/README.md). Do not publish directly into the live catalog before review.

## 2. Naming
Use a concise lowercase kebab-case slug, for example: `customer-support-ticket-routing`. Avoid personal names, client names and vague names such as `new-workflow-2`.

## 3. Required files
Each approved workflow should contain:
- `workflow.json` — n8n export with no live credentials.
- `README.md` — purpose, trigger, nodes, services, setup, permissions, limitations and recovery.
- `workflow-architecture.svg` — static diagram matching the exported connections.
- `workflow-card.svg` — unique project cover in the portfolio visual style.
- `CHANGELOG.md` — meaningful version history.
- `screenshots/` — optional genuine, sanitized evidence.

## 4. Review checklist
1. Confirm origin and permission to publish.
2. Inspect every node, expression, URL, header and sample payload.
3. Remove credentials, tokens, private webhook URLs and real customer data.
4. Record n8n version, community nodes and external services.
5. Document required permissions and credential setup (names only, never values).
6. Include human approval for consequential actions such as sending or publishing.
7. Validate JSON locally with the repository validation script.
8. Confirm the architecture diagram matches the JSON.
9. Test with dummy data in a separate workspace and record what was tested.
10. Build an individual ZIP and update both catalog and download index.

## 5. Published layout
```text
automation/n8n/projects/<workflow-slug>/
├── README.md
├── workflow.json
├── workflow-card.svg
├── workflow-architecture.svg
├── CHANGELOG.md
└── screenshots/
```

Archive: `downloads/n8n-workflows/<workflow-slug>.zip`

## 6. Import and activation
Import into a test workflow first. Reconnect credentials in your own n8n instance, verify every node and expression, and test with dummy data. Keep it inactive until reviewed. Exports from this repository do not carry usable credentials.

## 7. Local publishing
Run the existing local validation and ZIP-building scripts before committing. GitHub Actions are not required. Update the workflow index only after files, diagrams and download links have been checked.
