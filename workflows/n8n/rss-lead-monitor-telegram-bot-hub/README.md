<p align="center"><a href="./rss-lead-monitor-telegram-bot-hub.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Workflow%20ZIP-0F766E?style=for-the-badge&logo=n8n&logoColor=white" alt="Download rss-lead-monitor-telegram-bot-hub workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/rss-lead-monitor-telegram-bot-hub/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# RSS Lead Monitor & Telegram Bot Hub

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-portfolio?style=for-the-badge&logo=github&label=Star%20the%20portfolio" alt="Star the portfolio"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="RSS Lead Monitor &amp; Telegram Bot Hub workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Hourly RSS monitoring, lead filtering/scoring, tracker storage, Telegram confirmation and live-fetch bot, telemetry, error handling and system webhook.</p>
<p><strong>Platform:</strong> n8n · <strong>Nodes:</strong> 86</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/rss-lead-monitor-telegram-bot-hub/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/rss-lead-monitor-telegram-bot-hub.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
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
1. Import only a reviewed, sanitized workflow export when it is added to this folder.
2. Recreate credentials inside your own n8n instance.
3. Replace account-specific IDs, URLs and destinations with your own test configuration.
4. Test with synthetic data in a separate workspace.
5. Verify each branch and error path before enabling schedules or live triggers.

## Project-specific notes
Selected latest 86-node export from palestine_latest.zip. Dedicated security hardening is still required before live use.

## Repository layout
- `README.md` — project overview and setup summary
- `docs/setup.md` — configuration checklist
- `screenshots/` — visual evidence, after privacy review

## Validation
Static archive review only. This page does not claim that the workflow was successfully imported, fully executed, or production-ready.

## Package security note

Configure `SYSTEM_WEBHOOK_TOKEN` and the trusted, admin-controlled
`AUTOMATION_WEBHOOK_URL` n8n variable before testing.

Persistent idempotency protection is not implemented. Additional testing
is required before production use.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download rss-lead-monitor-telegram-bot-hub.zip](../../../../downloads/n8n-workflows/rss-lead-monitor-telegram-bot-hub.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->


## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/RSS-27364b?style=for-the-badge&logo=rss&logoColor=white" alt="RSS"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Gemini-27364b?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Webhook-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="Webhook"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/Schedule-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/RSS-Feed-Read-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="RSS Feed Read"> <img src="https://img.shields.io/badge/Code-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Code"> <img src="https://img.shields.io/badge/Data-Table-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Data Table"> <img src="https://img.shields.io/badge/Telegram-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Telegram"> <img src="https://img.shields.io/badge/Telegram-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Telegram Trigger"> <img src="https://img.shields.io/badge/IF-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="IF"> <img src="https://img.shields.io/badge/Switch-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Switch"> <img src="https://img.shields.io/badge/HTTP-Request-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="HTTP Request"> <img src="https://img.shields.io/badge/Merge-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Merge"> <img src="https://img.shields.io/badge/Google-Gemini-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Google Gemini"> <img src="https://img.shields.io/badge/Error-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Error Trigger"> <img src="https://img.shields.io/badge/Webhook-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Webhook"> <img src="https://img.shields.io/badge/Set-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Set"> <img src="https://img.shields.io/badge/Respond-to-Webhook-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Respond to Webhook">

## ⭐ Support & follow

- [Star the complete automation portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers)
- [Follow Muhammad Farhan on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Portfolio repository](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
