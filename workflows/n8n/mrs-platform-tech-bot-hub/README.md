<p align="center">
  <a href="./mrs-platform-tech-bot-hub.zip"><img src="https://img.shields.io/badge/Download%20ZIP-0F766E?style=for-the-badge" alt="Download workflow ZIP"></a>
  <a href="../../README.md"><img src="https://img.shields.io/badge/All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a>
</p>

# MRS Platform Tech — Full Bot Hub & Monitor

<p align="center">
  <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=flat-square&logo=github&label=Stars" alt="GitHub stars"></a>
  <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=flat-square&logo=github&label=Followers" alt="GitHub followers"></a>
</p>

A sanitized 18-node n8n workflow baseline for MRS website/LMS monitoring, lead tracking, Telegram notifications, callback routing and page snapshots.

## Screenshots

The images below are separate links so each can be opened at its original resolution.

**Workflow canvas**

<p align="center">
  <a href="./screenshots/workflow-overview-001.webp"><img src="./screenshots/workflow-overview-001.webp" alt="Workflow canvas overview" width="100%"></a>
</p>

**Callback routing**

<p align="center">
  <a href="./screenshots/callback-execution-002.webp"><img src="./screenshots/callback-execution-002.webp" alt="Callback routing view" width="100%"></a>
</p>

**Telegram response example**

<p align="center">
  <a href="./screenshots/telegram-response-003.webp"><img src="./screenshots/telegram-response-003.webp" alt="Telegram response example" width="100%"></a>
</p>

## Architecture

<p align="center">
  <a href="./workflow-architecture.svg"><img src="./workflow-architecture.svg" alt="Static architecture diagram generated from the exported workflow JSON" width="88%"></a>
</p>

<sub>Static representation of the exported node graph and its main-output connections. It is not a live execution trace. Open the diagram separately for a larger view.</sub>

## Workflow snapshot

| Item | Details |
|---|---|
| Platform | n8n |
| Exported nodes | 18 |
| Public export | Sanitized and inactive (`active: false`) |
| Main functions | Website/LMS monitoring, lead tracking, Telegram alerts, callback routing and page snapshots |
| Workflow JSON | [View/download JSON](./workflow.json) |
| ZIP package | [Download ZIP](./mrs-platform-tech-bot-hub.zip) |
| n8n | [Open n8n Cloud](https://app.n8n.cloud/register) |

**Scope note:** documentation and static review only. This repository does not claim successful import, live execution or production readiness.

## What it demonstrates

- Workflow orchestration and integration design.
- Data transformation and conditional routing.
- Website and LMS monitoring concepts.
- Telegram alert and callback handling.

## Setup

1. Download and extract the ZIP package, or use `workflow.json` directly.
2. Import the JSON into a separate n8n workspace.
3. Recreate required credentials in your own n8n instance.
4. Replace account-specific IDs, URLs, tables and destinations.
5. Review every node, expression and outbound request.
6. Test with synthetic data before enabling any schedule, webhook or external action.

See [the setup checklist](./docs/setup.md) for additional safety and configuration notes.

## Project-specific notes

The public package contains the selected original 18-node baseline. An incomplete 21-node extension with an unconnected Gemini Lead Analyst node is retained separately as a local review backup and is not part of this public package.

## Repository contents

- `workflow.json` — reviewed 18-node export.
- `README.md` — project overview and usage notes.
- `docs/setup.md` — configuration and safety checklist.
- `screenshots/` — workflow and response reference images.
- `workflow-architecture.svg` — static architecture overview.

## Validation

Static JSON and archive review only. No claim is made here of successful import, live execution, integration testing or production readiness.

## Platform and integrations

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a>
<img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram">

The workflow JSON is the source of truth for the actual node configuration.

## Connect

[GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper) · [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)
