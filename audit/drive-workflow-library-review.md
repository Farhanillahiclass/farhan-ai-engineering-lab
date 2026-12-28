# Google Drive Workflow Library Review

**Review date:** 2026-12-28  
**Sources:** The two ZIP archives supplied in this conversation.  
**Scope:** Static review of n8n JSON exports, manifests, and available setup documents. No workflow was imported or executed during this review.

## Executive decision

The archives contain several complete n8n exports, multiple duplicate/older versions, and several metadata-only JSON files. The recommendations below are based on structure and code inspection, not runtime success.

### Recommended primary candidates

| Priority | Workflow | Source file | Decision |
|---|---|---|---|
| 1 | RSS Lead Monitor & Telegram Bot Hub | `RSS Lead Monitor & Telegram Bot Hub (6).json` | Select as the main version over the 41-node `(3)` copy, but fix security issues before import/use. It has 56 functional nodes plus 30 sticky notes, error handling, webhook/API features, and more telemetry. |
| 2 | Task 2 - AI Lead Research & Personalized Outreach | `lead_research_outreach_workflow.json` | Strong multi-stage lead research, drafting, human approval, sending, reply classification, and follow-ups. Setup placeholders and credentials must be completed; test with dummy leads first. |
| 3 | CV Job Hunter v2 - Remote Jobs | `cv-job-hunter-v2.json` | Good end-to-end workflow with CV intake, job aggregation, filtering, AI scoring, tracker, and notifications. Remove embedded personal identifiers and configure credentials before any public release. |
| 4 | Palestine History Daily Post (Researcher edition) | `Palestine-History-Workflow_2026-11-15.json` | Strong multi-agent research/writing/fact-checking design with source dossier and fallback paths. Requires credential setup and careful human review. The Instagram step is a manual handoff, not direct Instagram publishing. |
| 5 | Next Apply - Native Telegram Engine | `Next Apply - Native Telegram Engine.json` | Prefer this over the WhatsApp variant. It has six RSS feeds, RemoteOK, scoring/deduplication, batching, and Telegram delivery. Improve the scoring method and remove the unsubstantiated “verified opportunities” wording before showcasing. |
| 6 | MRS Platform Tech — Full Bot Hub & Monitor | `MRS Platform Tech - Full Bot Hub & Monitor.json` | Prefer this 18-node full bot-hub export over the overlapping 12-node Monitor & Alert Copy export as the main MRS showcase. Configure Telegram credentials and validate the Data Table setup. |
| 7 | Daily Evening Digest Slack | `Daily Evening Digest Slack.json` | Clean, compact six-node digest workflow. Requires valid SerpAPI and Slack credentials and live execution tests. |
| 8 | Hotel Groups Enrichment | `hotel_groups_enrichment_workflow.json` | Useful specialist workflow for role/contact enrichment and phone validation. Replace all credential and sheet placeholders; remove client-specific sheet references from public documentation. |

## Duplicate/version decisions

### RSS Lead Monitor & Telegram Bot Hub
- **Keep as primary:** `RSS Lead Monitor & Telegram Bot Hub (6).json` (86 total nodes: 56 functional + 30 sticky notes).
- **Do not showcase as a second project:** `RSS Lead Monitor & Telegram Bot Hub (3).json` (41 total nodes: 33 functional + 8 sticky notes). Keep it only as a historical fallback until the newer version passes tests.
- The newer version adds error handling, telemetry, system webhook actions, audit logs, rate/session controls, and dead-letter/replay preparation.
- **Blocking security findings:** the webhook guard accepts requests when its expected token variable is empty; this must fail closed. The external dispatch node can use a callback URL supplied in the request payload, creating an unsafe outbound-request/SSRF risk unless destinations are strictly allow-listed. Add enforced idempotency rather than only generating/passing an idempotency key. Review these before using the webhook features.

### MRS Platform Tech
- **Keep as primary:** `MRS Platform Tech - Full Bot Hub & Monitor.json` (18 nodes).
- **Do not showcase as a duplicate:** `MRS Platform Tech - Monitor & Alert Copy.json` (12 nodes). It overlaps in monitoring and alerting but has a narrower feature set. Retain only if the separate Gmail alert variant is specifically needed.

### Next Apply
- **Keep as primary:** `Next Apply - Native Telegram Engine.json`.
- **Exclude for now:** `Next Apply - Detailed Realtime AI Opportunities Pipeline_Whatsapp.json`. Its Green API URL contains a credential-like token directly in the workflow export. Revoke/rotate that token if it is real, then move credentials into n8n credentials rather than a URL. Do not publish the current file.

## Files that are not importable workflow exports

The following JSON files are manifests, descriptions, or empty workflow shells rather than full node-and-connection exports:
- Healthcare Provider Matching & Ranking Engine (including V2 manifest)
- AI Content Publishing Workflow for Directory & Social V4 manifest
- Marketing Multi-Agent Audit & Approval Hub
- CRM Weekly Sales Intelligence & Digest
- Voice AI Call Summarizer & CRM Router
- MRS Platform Tech manifest-only copies

Their DOCX guides describe substantial workflows, but the corresponding full n8n node graphs were not present in these archives. Do not treat them as importable JSON until the actual exports are supplied.

## Privacy and credential cleanup

- The CV Job Hunter export contains personal configuration values (including contact and service identifiers). Replace these with safe placeholders or environment variables before committing publicly.
- The WhatsApp variant contains a credential-like token in its request URL. Rotate it if it is genuine and remove it from any public copy.
- Task 2 and Hotel Groups Enrichment contain setup placeholders such as sheet IDs and API credential references. Complete these only in the intended private n8n environment.
- n8n credential IDs in exports are instance-specific references, not portable credentials. Reassign credentials in the destination n8n instance.
- Review all DOCX/XLSX files for client, contact, or sheet information before public upload.

## Static validation results

- The complete JSON exports parsed successfully, and their connection references resolved to existing node names.
- No unconnected non-sticky-note nodes were detected in the complete exports inspected.
- This does **not** prove that node parameters, expressions, credentials, API limits, external services, or runtime behavior work.
- The ZIPs did not include n8n execution history/logs proving successful runs. Exported `active` flags are not runtime test evidence.

## Required next validation

1. Patch the RSS v6 webhook token check to fail closed when the expected token is missing.
2. Add a strict allow-list for outbound callback destinations and enforce idempotency.
3. Rotate the exposed Green API token and remove the WhatsApp export from public candidates.
4. Sanitize personal/client identifiers in CV Job Hunter and Hotel Groups materials.
5. Import each selected workflow into a separate test workspace, map credentials, and run safe test data.
6. Capture successful and failed execution evidence before marking any workflow as tested or production-ready.

**Status:** Recommended shortlist selected; no source workflow was modified, deleted, activated, or migrated by this review.
