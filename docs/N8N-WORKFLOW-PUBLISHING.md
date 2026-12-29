# n8n Workflow Publishing Guide

Use this process for every future workflow added to the portfolio.

## 1. Intake
Create a folder in [automation/n8n/INBOX](../automation/n8n/INBOX/README.md) using a concise lowercase kebab-case slug, for example `customer-support-ticket-routing`. Add an uncredentialed `workflow.json` and a completed `intake.md`. Do not publish directly into the live catalog before review.

## 2. Review and sanitize
- Confirm the workflow's origin and permission to publish.
- Inspect every node, expression, URL, header and sample payload.
- Remove credentials, tokens, private webhook URLs and real customer data.
- Keep the exported workflow inactive.
- Record n8n version, community nodes, external services and required permissions.
- Include human approval for consequential actions such as sending or publishing.
- Test with dummy data in a separate workspace.

## 3. Publish folder
After review, create the published folder:

```text
automation/n8n/projects/<workflow-slug>/
├── README.md
├── workflow.json
├── workflow-card.svg
├── workflow-architecture.svg
├── CHANGELOG.md
└── screenshots/   # optional, genuine and sanitized
```

Also create the build input folder:

```text
build/n8n-workflows/<workflow-slug>/
├── README.md
└── workflow.json
```

Copy the reviewed README and sanitized workflow JSON into both locations. The published folder is the user-facing project page; the build folder is the clean package input used by the ZIP builder.

## 4. Validate and build locally

Run these commands from the portfolio repository root:

```powershell
python scripts/validate-n8n-exports.py
python scripts/build-audit-n8n-zips.py
```

The JSON validator checks the published workflow exports. The ZIP builder checks that source and build folders match, scans for common hardcoded-secret patterns, verifies node connections and inactive status, and builds one ZIP per workflow containing its README and JSON export. The builder now uses the actual folder set, so it does not need a hard-coded workflow count.

These are static checks, not proof of successful import or runtime behaviour.

## 5. Update the catalog

After validation succeeds:
1. Add a two-column card to `automation/n8n/projects/README.md` with the workflow guide, architecture map, JSON and ZIP links.
2. Add one row to `downloads/n8n-workflows/README.md`.
3. Keep the cards balanced. If the final row has one workflow, make that card span both columns instead of leaving an empty cell.
4. Update the total workflow count in relevant overview text.
5. Commit the workflow folder, build input, generated ZIP and index changes together.

## 6. Import and activate
Import the JSON into a separate test workspace. Reconnect credentials in your own n8n instance, verify every node and expression, and test with dummy data. Keep it inactive until the owner has reviewed the configuration. Exports from this repository do not carry usable credentials.

## 7. Release layout
Archive: `downloads/n8n-workflows/<workflow-slug>.zip`

Never commit live credentials, tokens, passwords, private webhook URLs, private customer records or confidential payloads.
