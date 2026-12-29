<p align="center"><a href="./palestine-history-daily-publisher.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download palestine-history-daily-publisher workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/palestine-history-daily-publisher/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# Palestine History Daily Publisher

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><a href="https://youtu.be/td_Mdv8ZgPw"><img src="https://img.youtube.com/vi/td_Mdv8ZgPw/hqdefault.jpg" alt="▶ Watch Palestine History Daily Publisher demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Palestine History Daily Post workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Historical research and content drafting, media/caption preparation and review/publishing flow.</p>
<p><strong>Platform:</strong> n8n · <strong>Nodes:</strong> 19</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/palestine-history-daily-publisher/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/palestine-history-daily-publisher/palestine-history-daily-publisher.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/td_Mdv8ZgPw">▶ Watch demo</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Historical research and content drafting, media/caption preparation and review/publishing flow.

## Workflow details
- Source snapshot: reviewed n8n backup archive
- Node count: 19
Release status: the 19-node workflow JSON and ZIP package are available for review. Configure your own credentials and review all publishing destinations before testing.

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
Selected latest 19-node Palestine export. Human fact-check and image licensing review required.

## Repository layout
- `README.md` — project overview and setup summary
- `docs/setup.md` — configuration checklist
- Screenshots: none are currently published in this repository folder.

## Validation
Static archive review only. This page does not claim that the workflow was successfully imported, fully executed, or production-ready.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 19 |
| Activation state | Inactive (active: false) |
| Triggers | Manual trigger, schedule trigger and Telegram button callback |
| Services represented | Google Gemini, Wikipedia search tool, HTTP image generation endpoint, n8n Data Tables, Telegram and Gmail |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

A topic is selected from a Data Table and passed to a research/caption agent using Wikipedia search and Gemini. Structured output parsing validates the generated content; a fallback caption path is present. An HTTP request prepares a post image. The workflow sends preview material for review, provides a Telegram “post now” callback, marks the topic as posted, and has channel/email delivery branches.

### Editorial and safety review

Historical content requires careful source checking. Verify dates, names, quotations, context and claims against reliable primary or scholarly sources; AI output and a single encyclopedia source are not sufficient fact-checking. Keep a human editorial approval step before publication. Confirm image generation/licensing terms, attribution, platform rules, recipient/channel IDs and duplicate-topic handling. Test research failure, parser failure, image failure, approval/rejection and send failure using sample topics. The JSON is inactive and static review is not evidence of publication.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Gemini-27364b?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Wikipedia-27364b?style=for-the-badge&logo=wikipedia&logoColor=white" alt="Wikipedia"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Data_Table-FF6D5A?style=flat-square" alt="Data Table"> <img src="https://img.shields.io/badge/n8n_node-AI_Agent-FF6D5A?style=flat-square" alt="AI Agent"> <img src="https://img.shields.io/badge/n8n_node-Wikipedia_Tool-FF6D5A?style=flat-square" alt="Wikipedia Tool"> <img src="https://img.shields.io/badge/n8n_node-Structured_Output_Parser-FF6D5A?style=flat-square" alt="Structured Output Parser"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram"> <img src="https://img.shields.io/badge/n8n_node-Gmail-FF6D5A?style=flat-square" alt="Gmail"> <img src="https://img.shields.io/badge/n8n_node-Manual_Trigger-FF6D5A?style=flat-square" alt="Manual Trigger"> <img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-Google_Gemini_Chat_Model-FF6D5A?style=flat-square" alt="Google Gemini Chat Model"> <img src="https://img.shields.io/badge/n8n_node-Set-FF6D5A?style=flat-square" alt="Set">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)