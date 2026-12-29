<p align="center"><a href="./mrs-live-student-lead-generation.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download mrs-live-student-lead-generation workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/mrs-live-student-lead-generation/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# MRS Live Student Lead Generation & Email Outreach

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="MRS Live Student Lead Gen &amp; Email Outreach workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>MRS-related lead discovery, student research, outreach preparation and activity logging.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/mrs-live-student-lead-generation/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/mrs-live-student-lead-generation/mrs-live-student-lead-generation.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


MRS-related lead discovery, student research, outreach preparation and activity logging.

- **Source:** reviewed n8n backup archive
- **Nodes:** 25
- Release: sanitized workflow JSON and ZIP package are available for review. Configure your own credentials before testing.

## Setup
1. Use a separate n8n test workspace.
2. Import the published workflow.json into a separate n8n test workspace.
3. Reconnect credentials inside n8n and replace account-specific IDs with your own test values.
4. Use synthetic data; check success and failure branches before activation.

## Project notes
Selected over overlapping 22-node student outreach draft. Consent and contact safeguards required.

Static review is not runtime certification. No production-readiness claim is made.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 25, including 5 sticky notes |
| Activation state | Inactive (`active: false`) |
| Entry point | Manual trigger |
| Sources/services represented | MRS pages, GitHub student search, Firecrawl, web-search HTTP requests, Ollama, n8n Data Tables and Gmail |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

The workflow loads MRS configuration, fetches the MRS internships and home pages, parses available programme information, searches GitHub for relevant student profiles, fetches profile details and filters for candidate email data. A fallback web search can supplement discovery. Results are combined, checked against a contacted-lead Data Table, and passed to an Ollama-backed email drafting chain. The workflow prepares the email, sends an invitation through Gmail, logs the lead and waits between loop iterations.

### Configuration and safety review

Review the public-page sources, search queries, Firecrawl account, Ollama model, Data Table schema and Gmail sender. Public profile information is still personal data: collect only what is necessary, document a lawful purpose, respect source terms, avoid sensitive profiling, provide opt-out/suppression handling and set retention limits. Keep sends disabled while testing. Use synthetic profiles and test duplicate records, missing/invalid emails, web fallback failures, LLM output errors and Gmail rate limits before any real outreach.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Firecrawl-27364b?style=for-the-badge&logo=firecrawl&logoColor=white" alt="Firecrawl"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Ollama-27364b?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Manual_Trigger-FF6D5A?style=flat-square" alt="Manual Trigger"> <img src="https://img.shields.io/badge/n8n_node-Set-FF6D5A?style=flat-square" alt="Set"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Firecrawl-FF6D5A?style=flat-square" alt="Firecrawl"> <img src="https://img.shields.io/badge/n8n_node-Data_Table-FF6D5A?style=flat-square" alt="Data Table"> <img src="https://img.shields.io/badge/n8n_node-LLM_Chain-FF6D5A?style=flat-square" alt="LLM Chain"> <img src="https://img.shields.io/badge/n8n_node-Gmail-FF6D5A?style=flat-square" alt="Gmail"> <img src="https://img.shields.io/badge/n8n_node-Wait-FF6D5A?style=flat-square" alt="Wait"> <img src="https://img.shields.io/badge/n8n_node-Split_In_Batches-FF6D5A?style=flat-square" alt="Split In Batches"> <img src="https://img.shields.io/badge/n8n_node-Ollama_Chat_Model-FF6D5A?style=flat-square" alt="Ollama Chat Model">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)