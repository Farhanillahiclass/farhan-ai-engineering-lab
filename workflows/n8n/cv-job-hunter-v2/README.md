<p align="center"><a href="./cv-job-hunter-v2.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download cv-job-hunter-v2 workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/cv-job-hunter-v2/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# CV Job Hunter V2

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><a href="https://youtu.be/QWFjVAurx3o"><img src="https://img.youtube.com/vi/QWFjVAurx3o/hqdefault.jpg" alt="▶ Watch CV Job Hunter V2 demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="CV Job Hunter v2 - Remote Jobs (Portable) workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>CV/profile processing, remote job aggregation, matching, tracking and notifications.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/cv-job-hunter-v2/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/cv-job-hunter-v2/cv-job-hunter-v2.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/QWFjVAurx3o">▶ Watch demo</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


CV/profile processing, remote job aggregation, matching, tracking and notifications.

- **Source:** reviewed n8n backup archive
- **Nodes:** 30
Release: workflow JSON and ZIP package are available for review. This collection export uses Ollama; configure your own model connection and credentials before testing.

## Setup
1. Use a separate n8n test workspace.
2. Import the published workflow.json into a separate n8n test workspace.
3. Reconnect credentials inside n8n and replace account-specific IDs with your own test values.
4. Use synthetic data; check success and failure branches before activation.

## Project notes
Keep CV/profile data private and use synthetic test records.

Static review is not runtime certification. No production-readiness claim is made.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 30, including 4 sticky notes |
| Activation state | Inactive (`active: false`) |
| Entry points | CV upload form and scheduled job search |
| Sources/services represented | Remotive, RemoteOK, Ollama, Google Sheets, Telegram and Gmail |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

The form accepts a CV file, extracts text and sends it to an Ollama-backed LLM chain. Structured output is normalized into a profile and saved to Google Sheets. The job-search lane fetches listings from Remotive and RemoteOK, reads existing tracked jobs, cleans and filters results, scores matches against the saved profile, keeps qualifying matches and stores job rows. A digest is then prepared and delivered through Telegram and Gmail. A schedule trigger provides recurring job-search processing.

### Configuration and safety review

Configure the form, Ollama model endpoint/model name, Sheets document and tabs, Telegram chat and Gmail sender/recipient. Review job-source terms, request limits, deduplication keys, scoring thresholds and the LLM output schema. CVs contain personal information: use synthetic CVs during testing, restrict access to uploaded files and sheet rows, set retention/deletion rules, and never publish actual applicant data. Test malformed files, empty CV text, duplicate listings, missing job fields, LLM parse failures and notification errors.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Sheets-27364b?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Ollama-27364b?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Form_Trigger-FF6D5A?style=flat-square" alt="Form Trigger"> <img src="https://img.shields.io/badge/n8n_node-Set-FF6D5A?style=flat-square" alt="Set"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Extract_From_File-FF6D5A?style=flat-square" alt="Extract From File"> <img src="https://img.shields.io/badge/n8n_node-LLM_Chain-FF6D5A?style=flat-square" alt="LLM Chain"> <img src="https://img.shields.io/badge/n8n_node-Structured_Output_Parser-FF6D5A?style=flat-square" alt="Structured Output Parser"> <img src="https://img.shields.io/badge/n8n_node-Google_Sheets-FF6D5A?style=flat-square" alt="Google Sheets"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Filter-FF6D5A?style=flat-square" alt="Filter"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram"> <img src="https://img.shields.io/badge/n8n_node-Gmail-FF6D5A?style=flat-square" alt="Gmail"> <img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-Ollama_Chat_Model-FF6D5A?style=flat-square" alt="Ollama Chat Model">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)