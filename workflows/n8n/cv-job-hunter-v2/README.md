<p align="center"><a href="./cv-job-hunter-v2.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Workflow%20ZIP-0F766E?style=for-the-badge&logo=n8n&logoColor=white" alt="Download cv-job-hunter-v2 workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/cv-job-hunter-v2/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# CV Job Hunter V2

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-portfolio?style=for-the-badge&logo=github&label=Star%20the%20portfolio" alt="Star the portfolio"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><a href="https://youtu.be/QWFjVAurx3o"><img src="https://img.youtube.com/vi/QWFjVAurx3o/hqdefault.jpg" alt="▶ Watch CV Job Hunter V2 demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="CV Job Hunter v2 - Remote Jobs (Portable) workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>CV/profile processing, remote job aggregation, matching, tracking and notifications.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/cv-job-hunter-v2/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/cv-job-hunter-v2.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/QWFjVAurx3o">▶ Watch demo</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


CV/profile processing, remote job aggregation, matching, tracking and notifications.

- **Source:** reviewed n8n backup archive
- **Nodes:** 30
Release: workflow JSON and ZIP package are available for review. This portfolio export uses Ollama; configure your own model connection and credentials before testing.

## Setup
1. Use a separate n8n test workspace.
2. Import the reviewed JSON when it is published.
3. Reconnect credentials inside n8n and replace account-specific IDs with your own test values.
4. Use synthetic data; check success and failure branches before activation.

## Project notes
Keep CV/profile data private and use synthetic test records.

Static review is not runtime certification. No production-readiness claim is made.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download cv-job-hunter-v2.zip](../../../../downloads/n8n-workflows/cv-job-hunter-v2.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->


## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Sheets-27364b?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Ollama-27364b?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/Form-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Form Trigger"> <img src="https://img.shields.io/badge/Set-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Set"> <img src="https://img.shields.io/badge/IF-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="IF"> <img src="https://img.shields.io/badge/Extract-From-File-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Extract From File"> <img src="https://img.shields.io/badge/LLM-Chain-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="LLM Chain"> <img src="https://img.shields.io/badge/Structured-Output-Parser-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Structured Output Parser"> <img src="https://img.shields.io/badge/Google-Sheets-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Google Sheets"> <img src="https://img.shields.io/badge/HTTP-Request-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="HTTP Request"> <img src="https://img.shields.io/badge/Code-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Code"> <img src="https://img.shields.io/badge/Filter-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Filter"> <img src="https://img.shields.io/badge/Telegram-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Telegram"> <img src="https://img.shields.io/badge/Gmail-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Gmail"> <img src="https://img.shields.io/badge/Schedule-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/Ollama-Chat-Model-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Ollama Chat Model">

## ⭐ Support & follow

- [Star the complete automation portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers)
- [Follow Muhammad Farhan on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Portfolio repository](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
