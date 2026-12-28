# FlowForge-AI — Workflow Structure Audit

**Date:** 2026-12-28  
**Source:** https://github.com/Farhanillahiclass/FlowForge-AI  
**Scope:** GitHub default-branch JSON structure inspection. No workflow was imported or executed.

## Findings

- Found 20 workflow folders, each with a `workflow.json` and a workflow README.
- Parsed all 20 JSON exports successfully.
- Each workflow contains 5–17 nodes.
- The JSON node metadata contains no n8n `credentials` objects in the inspected exports.
- All 20 workflow JSON files have `active: false`.
- The repository also contains three system-level JSON exports: main ingress, request processor, and central error handler.
- The workflow set uses Webhook, Schedule Trigger, Code, IF, Switch, Google Sheets, Gmail, Google Calendar, HTTP Request, Wait, YouTube, Telegram, Error Trigger, Merge, and Execute Workflow nodes.

**Interpretation:** The exports are structurally parseable JSON and appear to be templates requiring configuration. This inspection does not prove successful n8n import, credential setup, node compatibility, end-to-end execution, or production readiness.

## Per-workflow structure

| # | Workflow | Nodes | Main node families | Active |
|---:|---|---:|---|---|
| 01 | Lead Capture & CRM | 13 | Webhook, Code, IF, Google Sheets, Gmail | No |
| 02 | Lead Scoring & Routing | 10 | Webhook, Code, IF, Google Sheets, Gmail | No |
| 03 | Email Follow-up Sequence | 10 | Schedule, Code, Google Sheets, Gmail | No |
| 04 | Inbox Triage Assistant | 10 | Webhook, Code, IF, Gmail, Google Sheets | No |
| 05 | Customer Support Desk | 13 | Webhook, Code, IF, Google Sheets, Gmail | No |
| 06 | FAQ & Human Handoff | 7 | Webhook, Code, IF, Gmail | No |
| 07 | Meeting Booking System | 8 | Webhook, Code, IF, Google Calendar | No |
| 08 | Meeting Reminders | 10 | Schedule, Google Calendar, Code, Gmail, Google Sheets | No |
| 09 | Client Onboarding | 9 | Webhook, Code, IF, Google Sheets, Gmail | No |
| 10 | Invoice & Payment Reminders | 7 | Schedule, Google Sheets, Code, Gmail | No |
| 11 | Content Creation & Approval | 11 | Webhook, Code, IF, HTTP Request, Google Sheets, Gmail | No |
| 12 | Instagram Publishing Pipeline | 12 | Webhook, Code, IF, HTTP Request, Wait | No |
| 13 | YouTube Publishing Assistant | 11 | Webhook, Code, IF, HTTP Request, YouTube | No |
| 14 | Content Repurposing | 11 | Webhook, Code, IF, HTTP Request, Google Sheets, Gmail | No |
| 15 | Newsletter Campaign Builder | 13 | Webhook, Code, IF, Google Sheets, Gmail | No |
| 16 | Weekly Business Report | 12 | Schedule, Google Sheets, Code, Gmail, Merge | No |
| 17 | Feedback Routing | 11 | Webhook, Code, IF, Google Sheets, Gmail | No |
| 18 | Workflow Error Monitor | 5 | Error Trigger, Code, Gmail | No |
| 19 | API Health Monitor | 10 | Schedule, HTTP Request, Code, IF, Gmail | No |
| 20 | Telegram Business Assistant | 17 | Webhook, Code, Switch, Telegram, Google Sheets, IF, Gmail | No |

## Provisional portfolio shortlist

This shortlist is based on use-case breadth and apparent portfolio demonstration value, not runtime verification.

1. **01 — Lead Capture & CRM:** demonstrates event intake and CRM-style routing.
2. **02 — Lead Scoring & Routing:** demonstrates rule-based lead qualification.
3. **04 — Inbox Triage Assistant:** demonstrates inbox classification and routing.
4. **05 — Customer Support Desk:** demonstrates support request handling.
5. **07 — Meeting Booking System:** demonstrates calendar integration.
6. **09 — Client Onboarding:** demonstrates multi-step onboarding automation.
7. **11 — Content Creation & Approval:** demonstrates an approval-oriented content workflow.
8. **16 — Weekly Business Report:** demonstrates scheduled reporting and data aggregation.
9. **18 — Workflow Error Monitor:** demonstrates centralized error handling.
10. **19 — API Health Monitor:** demonstrates scheduled endpoint monitoring.

The other ten workflows remain in the FlowForge-AI source repository and may be linked from the portfolio's parent project page. This shortlist does not authorize copying or modifying any workflow.

## Required checks before publishing any selected JSON

1. Search every JSON export and associated setup guide for inline API keys, bearer tokens, passwords, private webhook URLs, email addresses, chat IDs, account IDs, and real personal data.
2. Review Code and HTTP Request node parameters for unsafe hard-coded values and unexpected external destinations.
3. Verify Execute Workflow references and parent/child routing identifiers against the intended imported workflow IDs.
4. Check n8n node versions and required external integrations.
5. Review each workflow README for exact credential setup and expected input/output examples.
6. Import only into an isolated test workspace, configure test credentials, and use synthetic data.
7. Record successful and failed acceptance tests; do not call an export production-ready without evidence.

## Security note

A zero count of credential objects in node metadata is not a complete secrets scan. Inline values, URLs, headers, code strings, sample payloads, and documentation may still expose sensitive information. Do not copy exports into the portfolio until those checks are completed.

## Current decision

- FlowForge-AI remains the original source project and is not being modified.
- Ten workflows are provisionally shortlisted for portfolio links/demonstrations.
- No JSON files have been copied into the portfolio repository.
- No workflows have been activated, imported, or executed.
- No runtime or production-readiness claim is made.
