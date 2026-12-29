# Sanitized n8n Workflow JSON Release Bundle

**Bundle:** `n8n-sanitized-workflow-exports.zip`  
**SHA-256:** `866f2216801c18b2af58fefe5b5de57faf8f83577299b9ce012277c8ed52c908`  
**Contents:** 17 selected workflow JSON exports.

## Static checks performed

- All 17 files parse as JSON.
- All 17 exports have unique node IDs within their workflow.
- All connection source and target node names resolve.
- Credential-binding objects were removed; credentials must be reconnected in n8n.
- Pinned execution data and instance metadata were removed.
- Static Telegram destinations, spreadsheet/document IDs and personal email values were replaced with placeholders where identified.
- Workflows are set inactive in the export bundle.
- Pattern scans found no common token formats in the prepared JSON.

## Important limitations

These are static sanitization and structural checks only. The workflows have not all been imported into a clean n8n workspace, and no claim is made that all nodes or branches execute successfully. Complex embedded code, provider-specific URLs, API permissions, and external service assumptions still require human review. In particular:
- RSS Lead Monitor V6 still needs the hardening steps in [its security guide](./security/rss-lead-monitor-v6-hardening.md).
- Autonomous Outreach Intelligence needs a manual review of its long embedded SQL/code and outbound-send controls.
- The multi-platform campaign workflow has a redacted API query parameter; reconnect its provider credential in n8n.
- Healthcare Provider Matching is a directory matching demonstration, not a clinical decision tool.

## Install the JSON files into the matching project folders

1. Download the ZIP bundle supplied with this project update.
2. Place the ZIP in the local repository root.
3. Extract it into the repository root, preserving folder paths. The bundle already contains:
   `automation/n8n/projects/<project-slug>/workflow.json`
4. Run `python scripts/validate-n8n-exports.py` and inspect the Git diff.
5. Commit and push the new JSON files.
6. Import each workflow into a separate n8n test workspace and reconnect credentials.

Do not activate all workflows after import. Test each project independently with synthetic data and safe destinations.

## Included workflow count

17 selected workflows. Duplicate variants, helper-only exports, and empty shells are intentionally excluded from this release bundle. Their decisions are documented in [the archive index](./archive/README.md).
