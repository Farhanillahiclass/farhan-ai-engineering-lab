<p align="center"><a href="./rss-lead-monitor-telegram-bot-hub.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download rss-lead-monitor-telegram-bot-hub workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/rss-lead-monitor-telegram-bot-hub/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# RSS Lead Monitor & Telegram Bot Hub

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="RSS Lead Monitor &amp; Telegram Bot Hub workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Hourly RSS monitoring, lead filtering/scoring, tracker storage, Telegram confirmation and live-fetch bot, telemetry, error handling and system webhook.</p>
<p><strong>Platform:</strong> n8n · <strong>Nodes:</strong> 86</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/rss-lead-monitor-telegram-bot-hub/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/rss-lead-monitor-telegram-bot-hub/rss-lead-monitor-telegram-bot-hub.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Hourly RSS monitoring, lead filtering/scoring, tracker storage, Telegram confirmation and live-fetch bot, telemetry, error handling and system webhook.

## Workflow details
- Source snapshot: reviewed n8n backup archive
- Node count: 86
Release status: sanitized workflow JSON and ZIP package are available for review. Configure your own credentials and the admin-controlled AUTOMATION_WEBHOOK_URL before testing.

## What this project demonstrates
- Workflow orchestration and integration design
- Data transformation and routing
- External service integration
- Error handling and operational visibility where implemented

## Setup
1. Import the reviewed `workflow.json` export into a separate n8n test workspace.
2. Recreate credentials inside your own n8n instance.
3. Replace account-specific IDs, URLs and destinations with your own test configuration.
4. Test with synthetic data in a separate workspace.
5. Verify each branch and error path before enabling schedules or live triggers.

## Project-specific notes
Selected latest 86-node export from palestine_latest.zip. Dedicated security hardening is still required before live use.

## Repository layout
- `README.md` — project overview and setup summary
- `docs/setup.md` — configuration checklist
- Screenshots: none are currently published in this repository folder.

## Validation
Static archive review only. This page does not claim that the workflow was successfully imported, fully executed, or production-ready.

## Package security note

Configure `SYSTEM_WEBHOOK_TOKEN` and the trusted, admin-controlled
`AUTOMATION_WEBHOOK_URL` n8n variable before testing.

Persistent idempotency protection is not implemented. Additional testing
is required before production use.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 86, including 30 sticky notes |
| Activation state | Inactive (active: false) |
| Triggers | Hourly schedule, Telegram bot trigger and system webhook |
| Services represented | Two RSS feeds, Google Gemini, n8n Data Tables, Telegram and HTTP requests |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main functional groups

- **Feed intake:** read two RSS feeds, merge items, filter/extract leads and build a digest.
- **Lead quality and tracking:** deduplication/quality gate, tracker storage, priority routing, lead fingerprint/decay logic and analytics/export builders.
- **Telegram hub:** callback acknowledgement, callback/text command routing, lead lookup, dynamic bot replies, confirmation handling and on-demand website fetch.
- **AI assistance:** Gemini lead intelligence, intent/budget classification, outreach/qualification brief and ROI/proposal brief generation.
- **Operational controls:** batch telemetry, SLA/outreach audit, error trigger and alert, system webhook routing, authentication check, unauthorized response, idempotency guard and dead-letter/replay preparation.

### Configuration and safety review

This is a large workflow with an external system webhook. Set the required SYSTEM_WEBHOOK_TOKEN and trusted admin-controlled AUTOMATION_WEBHOOK_URL before testing. Verify authentication, rate limiting, session state, webhook allow-listing, replay/idempotency behaviour and dead-letter handling. Persistent idempotency protection is not implemented according to the current package notes, so duplicate event processing remains a risk. Review all outbound requests, Telegram commands, data-table schemas and AI-generated business claims. Use synthetic leads and keep live actions disabled until each branch has been tested.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/RSS-27364b?style=for-the-badge&logo=rss&logoColor=white" alt="RSS"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Gemini-27364b?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Webhook-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="Webhook"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-RSS_Feed_Read-FF6D5A?style=flat-square" alt="RSS Feed Read"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Data_Table-FF6D5A?style=flat-square" alt="Data Table"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram"> <img src="https://img.shields.io/badge/n8n_node-Telegram_Trigger-FF6D5A?style=flat-square" alt="Telegram Trigger"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Switch-FF6D5A?style=flat-square" alt="Switch"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Merge-FF6D5A?style=flat-square" alt="Merge"> <img src="https://img.shields.io/badge/n8n_node-Google_Gemini-FF6D5A?style=flat-square" alt="Google Gemini"> <img src="https://img.shields.io/badge/n8n_node-Error_Trigger-FF6D5A?style=flat-square" alt="Error Trigger"> <img src="https://img.shields.io/badge/n8n_node-Webhook-FF6D5A?style=flat-square" alt="Webhook"> <img src="https://img.shields.io/badge/n8n_node-Set-FF6D5A?style=flat-square" alt="Set"> <img src="https://img.shields.io/badge/n8n_node-Respond_to_Webhook-FF6D5A?style=flat-square" alt="Respond to Webhook">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)