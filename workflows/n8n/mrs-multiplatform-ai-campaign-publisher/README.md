<p align="center"><a href="./mrs-multiplatform-ai-campaign-publisher.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download mrs-multiplatform-ai-campaign-publisher workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/mrs-multiplatform-ai-campaign-publisher/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# MRS Multi-Platform AI Campaign Publisher

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="MRS Official - 2. Multi-Platform AI Advertisement Publisher workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Campaign configuration, AI-assisted platform-specific copy and publishing branches with audit trail.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/mrs-multiplatform-ai-campaign-publisher/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/mrs-multiplatform-ai-campaign-publisher/mrs-multiplatform-ai-campaign-publisher.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Campaign configuration, AI-assisted platform-specific copy and publishing branches with audit trail.

- **Source:** reviewed n8n backup archive
- **Nodes:** 19
- **Release:** workflow JSON and ZIP are present in this collection. The export is inactive and requires separate platform API credentials and permission checks.

## Setup
1. Use a separate n8n test workspace.
2. Reconnect credentials inside n8n.
3. Replace account-specific IDs, URLs and destinations with test values.
4. Test all important branches with synthetic records before activation.

## Notes
Reconnect platform credentials and review platform publishing rules.

Static review is not runtime certification.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 19 |
| Activation state | Inactive (`active: false`) |
| Entry points | Execute-workflow trigger and daily 8 PM Pakistan-time schedule |
| Main services represented | Google Sheets, Gemini, WhatsApp Channel, Instagram Graph API, Facebook Page, LinkedIn Page and YouTube |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

The workflow reads a master configuration sheet and prepares a campaign prompt. Gemini generates campaign copy, then Code nodes parse the response and provide fallback content if required. Independent IF gates check whether each channel is enabled or its API is ready. Publishing requests are prepared for WhatsApp, Instagram, Facebook and LinkedIn; YouTube metadata is prepared as a separate branch. A Merge node combines platform results, builds a unified audit report and logs the campaign to the post log.

### Configuration and safety review

Reconnect each platform account separately. Confirm API versions, scopes, page/channel IDs, media requirements, content formats, rate limits and publishing eligibility. The existence of a branch does not guarantee that the relevant account has publishing access. Review AI-generated copy and media rights before publication. Test each channel disabled, enabled, failed and rate-limited using test accounts; verify that one platform failure does not incorrectly mark all platforms as successful. Confirm the 8 PM schedule uses the intended timezone.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Sheets-27364b?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Gemini-27364b?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/WhatsApp-27364b?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Instagram-27364b?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Facebook-27364b?style=for-the-badge&logo=facebook&logoColor=white" alt="Facebook"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/LinkedIn-27364b?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/YouTube-27364b?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Execute_Workflow_Trigger-FF6D5A?style=flat-square" alt="Execute Workflow Trigger"> <img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-Google_Sheets-FF6D5A?style=flat-square" alt="Google Sheets"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Merge-FF6D5A?style=flat-square" alt="Merge">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)