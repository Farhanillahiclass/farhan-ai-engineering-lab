# MRS Platform Tech — Full Bot Hub & Monitor

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-portfolio?style=for-the-badge&logo=github&label=Star%20the%20portfolio" alt="Star the portfolio"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

## Verified workflow screenshots

<table>
<tr>
<td width="33%" valign="top"><a href="https://raw.githubusercontent.com/Farhanillahiclass/farhan-ai-engineering-portfolio/main/evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-workflow-overview-001.webp"><img src="https://raw.githubusercontent.com/Farhanillahiclass/farhan-ai-engineering-portfolio/main/evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-workflow-overview-001.webp" alt="Full workflow canvas" width="100%"></a><p align="center"><sub>Full workflow canvas</sub></p></td>
<td width="33%" valign="top"><a href="https://raw.githubusercontent.com/Farhanillahiclass/farhan-ai-engineering-portfolio/main/evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-callback-execution-002.webp"><img src="https://raw.githubusercontent.com/Farhanillahiclass/farhan-ai-engineering-portfolio/main/evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-callback-execution-002.webp" alt="Callback routing view" width="100%"></a><p align="center"><sub>Callback routing view</sub></p></td>
<td width="33%" valign="top"><a href="https://raw.githubusercontent.com/Farhanillahiclass/farhan-ai-engineering-portfolio/main/evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-telegram-response-003.webp"><img src="https://raw.githubusercontent.com/Farhanillahiclass/farhan-ai-engineering-portfolio/main/evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-telegram-response-003.webp" alt="Telegram response example" width="100%"></a><p align="center"><sub>Telegram response example</sub></p></td>
</tr>
</table>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="MRS Platform Tech — Full Bot Hub &amp; Monitor workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>MRS website and LMS monitoring, lead tracking, Telegram alerts, callback routing and live page snapshots.</p>
<p><strong>Platform:</strong> n8n · <strong>Nodes:</strong> 18</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/mrs-platform-tech-bot-hub/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/mrs-platform-tech-bot-hub.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


MRS website and LMS monitoring, lead tracking, Telegram alerts, callback routing and live page snapshots.

## Workflow details

- Source: selected original 18-node workflow from the reviewed n8n backup archive.
- Node count: 18.
- Release status: sanitized public workflow export.
- Public export status: inactive (`active: false`).

## What this project demonstrates

- Workflow orchestration and integration design.
- Data transformation and routing.
- Website and LMS monitoring.
- Telegram alerts, callback handling and live page snapshots.

## Setup

1. Download the ZIP package and extract `workflow.json`.
2. Import the JSON into your own n8n workspace.
3. Recreate required credentials inside your own n8n instance.
4. Replace account-specific IDs, URLs, tables and destinations.
5. Review every node and expression.
6. Test with synthetic data in a separate workspace before activation.

## Project-specific notes

The selected public workflow is the original 18-node baseline. An incomplete 21-node extension containing an unconnected Gemini Lead Analyst node is retained separately as a local review backup and is not included in the public package.

## Repository layout

- `workflow.json` — reviewed 18-node workflow export.
- `README.md` — project overview and setup summary.
- `docs/setup.md` — configuration checklist.
- `screenshots/` — evidence, subject to privacy review.

## Validation

Static JSON and archive review only. This does not claim successful import, live execution, or production readiness.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download mrs-platform-tech-bot-hub.zip](../../../../downloads/n8n-workflows/mrs-platform-tech-bot-hub.zip)

Configure credentials securely in your own n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->


## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/Schedule-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/HTTP-Request-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="HTTP Request"> <img src="https://img.shields.io/badge/Merge-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Merge"> <img src="https://img.shields.io/badge/Code-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Code"> <img src="https://img.shields.io/badge/IF-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="IF"> <img src="https://img.shields.io/badge/Data-Table-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Data Table"> <img src="https://img.shields.io/badge/Telegram-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Telegram"> <img src="https://img.shields.io/badge/Telegram-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Telegram Trigger"> <img src="https://img.shields.io/badge/Switch-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Switch">

## ⭐ Support & follow

- [Star the complete automation portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers)
- [Follow Muhammad Farhan on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Portfolio repository](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
