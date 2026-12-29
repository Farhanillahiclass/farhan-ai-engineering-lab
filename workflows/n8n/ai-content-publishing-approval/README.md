<p align="center"><a href="./ai-content-publishing-approval.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download ai-content-publishing-approval workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/ai-content-publishing-approval/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# AI Content Publishing & Approval Workflow

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n workflow platform"></p>

<p align="center"><img src="https://img.shields.io/badge/Google%20Gemini-4285F4?style=flat-square&logo=google&logoColor=white" alt="Google Gemini"> <img src="https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white" alt="Telegram"> <img src="https://img.shields.io/badge/Meta-0668E1?style=flat-square&logo=meta&logoColor=white" alt="Meta"></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="AI Content Publishing Workflow for Directory &amp; Social workflow architecture generated from the exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Directory content discovery, AI copy drafting, guardrails, human approval routing, publishing dispatch and audit notifications.</p>
<p><strong>Platform:</strong> n8n · <strong>Nodes:</strong> 22</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/ai-content-publishing-approval/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/ai-content-publishing-approval/ai-content-publishing-approval.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Directory content discovery, AI copy drafting, guardrails, human approval routing, publishing dispatch and audit notifications.

## Workflow details
- Source snapshot: reviewed n8n backup archive
- Node count: 22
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
Selected latest archive export. Publishing credentials and destinations must be reconnected.

## Repository layout
- `README.md` — project overview and setup summary
- `docs/setup.md` — configuration checklist
- Screenshots: none are currently published in this repository folder.

## Validation
Static archive review only. This page does not claim that the workflow was successfully imported, fully executed, or production-ready.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 22, including 4 sticky notes |
| Activation state | Inactive (`active: false`) |
| Trigger | Hourly schedule |
| Main processing | HTTP directory fetches → normalization/deduplication → new-item check → Gemini copy generation → copy guardrails → approval routing |
| Human review | Telegram approval/hold/reject actions are parsed before publishing dispatch |
| External services represented | Google Gemini, Telegram, HTTP endpoints and Meta publishing payload dispatch |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

1. The schedule trigger polls the configured directory source.
2. Code nodes normalize and deduplicate incoming records.
3. The workflow checks whether new items exist before generating content.
4. Gemini drafts social copy; guardrail code validates copy and UTM tags.
5. Telegram sends an approval request. Callback handling routes approved, held or rejected decisions.
6. Approved items are dispatched to the Meta publishing endpoint; audit/status messages record the outcome.
7. A publish-error branch prepares an error notification and telemetry summary.

### Configuration and safety review

Replace directory endpoints, Meta destinations, Telegram chat IDs and any embedded environment values. Verify Meta API permissions, content format, media requirements and publishing policies. Keep human approval enabled. Test approval, rejection, malformed callback, empty-feed and publish-error branches with synthetic data. The export is inactive and static review does not prove any service connection works.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Gemini-27364b?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Google_Gemini-FF6D5A?style=flat-square" alt="Google Gemini"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)