<p align="center"><a href="./mrs-live-student-lead-generation.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Workflow%20ZIP-0F766E?style=for-the-badge&logo=n8n&logoColor=white" alt="Download mrs-live-student-lead-generation workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/mrs-live-student-lead-generation/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# MRS Live Student Lead Generation & Email Outreach

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-portfolio?style=for-the-badge&logo=github&label=Star%20the%20portfolio" alt="Star the portfolio"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="MRS Live Student Lead Gen &amp; Email Outreach workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>MRS-related lead discovery, student research, outreach preparation and activity logging.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/mrs-live-student-lead-generation/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/mrs-live-student-lead-generation.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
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
2. Import the reviewed JSON when it is published.
3. Reconnect credentials inside n8n and replace account-specific IDs with your own test values.
4. Use synthetic data; check success and failure branches before activation.

## Project notes
Selected over overlapping 22-node student outreach draft. Consent and contact safeguards required.

Static review is not runtime certification. No production-readiness claim is made.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download mrs-live-student-lead-generation.zip](../../../../downloads/n8n-workflows/mrs-live-student-lead-generation.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->


## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Firecrawl-27364b?style=for-the-badge&logo=firecrawl&logoColor=white" alt="Firecrawl"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Ollama-27364b?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/Manual-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Manual Trigger"> <img src="https://img.shields.io/badge/Set-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Set"> <img src="https://img.shields.io/badge/HTTP-Request-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="HTTP Request"> <img src="https://img.shields.io/badge/Code-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Code"> <img src="https://img.shields.io/badge/IF-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="IF"> <img src="https://img.shields.io/badge/Firecrawl-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Firecrawl"> <img src="https://img.shields.io/badge/Data-Table-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Data Table"> <img src="https://img.shields.io/badge/LLM-Chain-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="LLM Chain"> <img src="https://img.shields.io/badge/Gmail-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Gmail"> <img src="https://img.shields.io/badge/Wait-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Wait"> <img src="https://img.shields.io/badge/Split-In-Batches-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Split In Batches"> <img src="https://img.shields.io/badge/Ollama-Chat-Model-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Ollama Chat Model">

## ⭐ Support & follow

- [Star the complete automation portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers)
- [Follow Muhammad Farhan on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Portfolio repository](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
