# Consolidated n8n Backup Release-Readiness Audit

**Scope:** `recovered_workflows.zip` (28 JSON exports) and `palestine_latest.zip` (6 JSON exports), reviewed from the available archive copies.

## Inventory snapshot

| Archive | JSON exports | Nodes across exports | Empty exports |
|---|---:|---:|---:|
| recovered_workflows.zip | 28 | 374 | 2 |
| palestine_latest.zip | 6 | 184 | 0 |
| **Total** | **34** | **558** | **2** |

Two recovered files are empty workflow shells (0 nodes): `10_AI_Opportunities_&_Scholarship.json` and `26_MRS_Internship_Application_Int.json`. They are excluded from the showcase. Helper workflows are not counted as standalone portfolio projects when they only support a parent workflow.

## Release gate

**No raw workflow JSON from these archives is approved for public release by this audit.** The static scan found multiple configuration fields and values that require manual review. Pattern matches are heuristic flags, not proof that a value is a live credential. Do not copy any flagged values into public documentation.

Before publishing a selected workflow:
1. Inspect n8n credential references and every node parameter containing account-specific values.
2. Replace personal email addresses, chat identifiers, spreadsheet/document IDs, webhook paths, private hostnames, and client-specific data with clearly named placeholders.
3. Remove any embedded API key, bearer token, access token, password, secret, or credential-like URL parameter. If a real secret was exposed in a shared backup, rotate it with its provider.
4. Check external HTTP requests, callback URLs, webhook authentication, URL construction, and any user-controlled destination.
5. Validate workflow JSON structure, node IDs, and connection targets.
6. Import into a separate test workspace using test credentials and synthetic records.
7. Capture a successful execution screenshot and document tested conditions, limitations, and setup steps.
8. Publish only the sanitized export plus its README. Keep the original backup unchanged and private.

## Preferred sources already identified

- RSS Lead Monitor & Telegram Bot Hub: use the 86-node export from `palestine_latest.zip`; retain the separate hardening checklist. Security remediation and isolated test evidence remain release blockers.
- MRS Platform Tech — Full Bot Hub & Monitor: use the 21-node export from `palestine_latest.zip`, not the earlier 18-node export.
- Palestine History Daily Publisher: use the 19-node export from `palestine_latest.zip`; do not publish older Palestine variants as separate projects.
- Next Apply: use Native Telegram (17 nodes) as the primary version; do not showcase the overlapping WhatsApp version separately.
- UK Hotel Groups Research & Enrichment: use the 12-node Gemini + Crawl variant rather than the older 7-node draft.
- Building Materials Store: retain the 42-node parent workflow; its 2-node material sub-workflow is a helper, not a separate showcase project.
- Daily Evening Digest for Slack: retain the 6-node parent; its helper and error-handler exports are supporting components.

## Screenshot and video evidence policy

Screenshots supplied by the user should be stored under `evidence/screenshots/n8n/<project-slug>/` with descriptive, numbered names:
- `<project-slug>-workflow-overview-001.webp`
- `<project-slug>-execution-success-002.webp`
- `<project-slug>-telegram-output-003.webp`

Only attach a video link to a project after its content/title has been matched to that project. Unmapped links remain in the external-reference index and must not be guessed.

## What this audit does not claim

- A valid JSON parse or connected node graph does not prove runtime success.
- A successful execution screenshot proves only the displayed run and its visible scope, not all branches or production readiness.
- This report does not modify or delete any source archive or workflow export.
