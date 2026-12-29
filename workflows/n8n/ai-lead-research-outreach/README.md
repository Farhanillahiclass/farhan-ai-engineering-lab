<p align="center"><a href="./ai-lead-research-outreach.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Workflow%20ZIP-0F766E?style=for-the-badge&logo=n8n&logoColor=white" alt="Download ai-lead-research-outreach workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

# AI Lead Research & Outreach

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-portfolio?style=for-the-badge&logo=github&label=Star%20the%20portfolio" alt="Star the portfolio"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><a href="https://youtu.be/lsFmZfiaqXo"><img src="https://img.youtube.com/vi/lsFmZfiaqXo/hqdefault.jpg" alt="▶ Watch AI Lead Research & Outreach demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Task 2 - AI Lead Research &amp; Personalized Outreach workflow architecture generated from the exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; this is not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>A multi-stage n8n workflow for lead discovery, company research, outreach drafting, approval, email sending, reply classification and follow-up management.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/ai-lead-research-outreach/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/ai-lead-research-outreach.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/lsFmZfiaqXo">▶ Watch demo</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


A multi-stage n8n workflow for lead discovery, company research,
outreach drafting, approval, email sending, reply classification
and follow-up management.

## Workflow lanes

- **Lane A — Discover leads:** Scheduled or manual lead discovery,
  Apollo people search, enrichment, deduplication and lead tracking.
- **Lane B — Research and draft:** Company research, service matching,
  AI-assisted drafting and owner review.
- **Lane C — Approved outreach:** Send approved emails and track
  outreach status.
- **Lane D — Reply and follow-up:** Classify incoming replies,
  track lead responses and schedule follow-ups.

## Requirements

Configure your own services and credentials in n8n:

- Apollo
- Claude
- Gmail
- Google Sheets

The workflow export does not include your private credentials.
Reconnect the required accounts after importing.

## Import

1. Download and extract the ZIP.
2. Open your n8n workspace.
3. Import `workflow.json`.
4. Configure credentials and review all node settings.
5. Check spreadsheet IDs, email settings, schedules and expressions.
6. Test with synthetic data in a separate workspace.
7. Activate only after reviewing the workflow.

## Validation status

- Original workflow: 71 nodes.
- Node names and connections preserved in the sanitized copy.
- n8n credential references removed for safe account reassignment.
- Static JSON validation: performed during package creation.
- Live n8n execution: not yet verified.

Review the workflow before using it. This package does not include
private credentials or guarantee successful execution.


## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Sheets-27364b?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Anthropic-Claude-27364b?style=for-the-badge&logo=anthropic&logoColor=white" alt="Anthropic Claude"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/Schedule-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/Manual-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Manual Trigger"> <img src="https://img.shields.io/badge/Code-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Code"> <img src="https://img.shields.io/badge/HTTP-Request-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="HTTP Request"> <img src="https://img.shields.io/badge/Google-Sheets-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Google Sheets"> <img src="https://img.shields.io/badge/Split-In-Batches-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Split In Batches"> <img src="https://img.shields.io/badge/LLM-Chain-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="LLM Chain"> <img src="https://img.shields.io/badge/Anthropic-Chat-Model-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Anthropic Chat Model"> <img src="https://img.shields.io/badge/Structured-Output-Parser-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Structured Output Parser"> <img src="https://img.shields.io/badge/Gmail-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Gmail"> <img src="https://img.shields.io/badge/Filter-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Filter"> <img src="https://img.shields.io/badge/IF-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="IF"> <img src="https://img.shields.io/badge/Gmail-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Gmail Trigger">

## ⭐ Support & follow

- [Star the complete automation portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/stargazers)
- [Follow Muhammad Farhan on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Portfolio repository](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
