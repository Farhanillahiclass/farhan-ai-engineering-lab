<p align="center"><a href="./healthcare-provider-matching.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download healthcare-provider-matching workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/healthcare-provider-matching/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# Healthcare Provider Matching & Ranking Engine

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Healthcare Provider Matching &amp; Ranking Engine workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Provider-directory matching and ranked result preparation.</p>
<p><strong>Platform:</strong> n8n · <strong>Nodes:</strong> 16</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/healthcare-provider-matching/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/healthcare-provider-matching/healthcare-provider-matching.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Provider-directory matching and ranked result preparation.

## Workflow details
- Source snapshot: reviewed n8n backup archive
- Node count: 16
- Release status: sanitized workflow JSON and ZIP package are available for review. Configure your own credentials before testing.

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
Secondary demo only. Not a clinical decision tool; use synthetic records.

## Repository layout
- `README.md` — project overview and setup summary
- `docs/setup.md` — configuration checklist
- Screenshots: none are currently published in this repository folder.

## Validation
Static archive review only. This page does not claim that the workflow was successfully imported, fully executed, or production-ready.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 16, including 2 sticky notes |
| Activation state | Inactive (`active: false`) |
| Entry points | Patient-intake webhook and manual intake trigger |
| Services represented | Google Gemini, HTTP CRM/dashboard endpoint and Telegram |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

Webhook or manual intake enters a normalization/validation code node. Provider records are filtered and scored; an IF node checks whether valid matches exist. Gemini generates match reasoning, and an HTTP request prepares a dashboard/CRM dispatch. Code nodes enrich match details, create SLA/audit data and send Telegram match alerts. Separate branches log zero matches and CRM errors, then build telemetry.

### Configuration and safety review

This is a workflow demonstration, not a clinical decision-support system. Do not use it to diagnose, triage or select care for real patients. Use synthetic data only. Review the intake schema, provider data source, scoring weights, missing-data behaviour, ranking transparency, API authentication, access control and retention. Avoid collecting unnecessary health information. Test zero-match, invalid intake, unavailable CRM, duplicate submissions and Telegram failure paths.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Gemini-27364b?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Webhook-FF6D5A?style=flat-square" alt="Webhook"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Google_Gemini-FF6D5A?style=flat-square" alt="Google Gemini"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram"> <img src="https://img.shields.io/badge/n8n_node-Manual_Trigger-FF6D5A?style=flat-square" alt="Manual Trigger">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)