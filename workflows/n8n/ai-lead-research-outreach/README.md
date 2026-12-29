<p align="center"><a href="./ai-lead-research-outreach.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download ai-lead-research-outreach workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

# AI Lead Research & Outreach

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n workflow platform"></p>

<p align="center"><img src="https://img.shields.io/badge/Google%20Sheets-34A853?style=flat-square&logo=googlesheets&logoColor=white" alt="Google Sheets"> <img src="https://img.shields.io/badge/Anthropic-D97757?style=flat-square&logo=anthropic&logoColor=white" alt="Anthropic"> <img src="https://img.shields.io/badge/Gmail-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Gmail"></p>

<p align="center"><a href="https://youtu.be/lsFmZfiaqXo"><img src="https://img.youtube.com/vi/lsFmZfiaqXo/hqdefault.jpg" alt="▶ Watch AI Lead Research & Outreach demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Task 2 - AI Lead Research &amp; Personalized Outreach workflow architecture generated from the exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>A multi-stage n8n workflow for lead discovery, company research, outreach drafting, approval, email sending, reply classification and follow-up management.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/ai-lead-research-outreach/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/ai-lead-research-outreach/ai-lead-research-outreach.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/lsFmZfiaqXo">▶ Watch demo</a></p>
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



## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 71, including 5 sticky notes |
| Activation state | Inactive (`active: false`) |
| Triggers | Four scheduled lanes plus manual run paths and a Gmail reply trigger |
| Main services represented | Apollo HTTP API, Google Sheets, Claude/Anthropic, Gmail |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Four workflow lanes

1. **Discover leads:** scheduled/manual trigger → Apollo people search and enrichment → normalize and deduplicate → read/write lead rows in Google Sheets.
2. **Research and draft:** read service catalogue and new leads → fetch company website → build research prompt → Claude chain with structured output → save research and draft → log draft and notify owner review queue.
3. **Approved outreach:** read approved leads → validate drafted state and email availability → Gmail send → update lead status and outreach log. LinkedIn items are marked for manual handling rather than silently sent.
4. **Replies and follow-ups:** Gmail trigger identifies incoming replies → match sender to a lead → Claude classifies the reply → update lead and log response; a scheduled lane selects due follow-ups and sends Gmail follow-up messages.

### Configuration and safety review

Reconnect Apollo, Google Sheets, Anthropic and Gmail credentials. Review spreadsheet IDs, sender identity, schedules, lead filters, follow-up intervals and email templates. Add/verify consent, lawful-basis, suppression-list, unsubscribe and rate-limit controls before any real outreach. Test duplicate leads, missing email, unknown sender, positive/negative replies, Gmail failure and follow-up eligibility with synthetic records. The JSON is inactive; live execution is not established by static review.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Google-Sheets-27364b?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Anthropic-Claude-27364b?style=for-the-badge&logo=anthropic&logoColor=white" alt="Anthropic Claude"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Gmail-27364b?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-Manual_Trigger-FF6D5A?style=flat-square" alt="Manual Trigger"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Google_Sheets-FF6D5A?style=flat-square" alt="Google Sheets"> <img src="https://img.shields.io/badge/n8n_node-Split_In_Batches-FF6D5A?style=flat-square" alt="Split In Batches"> <img src="https://img.shields.io/badge/n8n_node-LLM_Chain-FF6D5A?style=flat-square" alt="LLM Chain"> <img src="https://img.shields.io/badge/n8n_node-Anthropic_Chat_Model-FF6D5A?style=flat-square" alt="Anthropic Chat Model"> <img src="https://img.shields.io/badge/n8n_node-Structured_Output_Parser-FF6D5A?style=flat-square" alt="Structured Output Parser"> <img src="https://img.shields.io/badge/n8n_node-Gmail-FF6D5A?style=flat-square" alt="Gmail"> <img src="https://img.shields.io/badge/n8n_node-Filter-FF6D5A?style=flat-square" alt="Filter"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Gmail_Trigger-FF6D5A?style=flat-square" alt="Gmail Trigger">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)