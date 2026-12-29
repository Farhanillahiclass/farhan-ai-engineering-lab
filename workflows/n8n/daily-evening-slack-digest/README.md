<p align="center"><a href="./daily-evening-slack-digest.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download daily-evening-slack-digest workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/daily-evening-slack-digest/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# Daily Evening Digest for Slack

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><a href="https://youtu.be/HcXO7-SIWKY"><img src="https://img.youtube.com/vi/HcXO7-SIWKY/hqdefault.jpg" alt="▶ Watch Daily Evening Digest for Slack demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Daily Evening Digest Slack workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Scheduled search and collection, digest formatting and Slack delivery.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/daily-evening-slack-digest/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/daily-evening-slack-digest/daily-evening-slack-digest.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/HcXO7-SIWKY">▶ Watch demo</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Scheduled search and collection, digest formatting and Slack delivery.

- **Source:** reviewed n8n backup archive
- **Nodes:** 6
- **Release:** workflow JSON and ZIP are present in this collection. The export is inactive and requires your own SerpAPI and Slack configuration.

## Setup
Use a separate n8n test workspace, reconnect credentials inside n8n, replace private configuration, and test with synthetic data before activation.

## Notes
Main digest selected; helper and error handler remain supporting workflows.

Static review is not runtime certification.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 6 |
| Activation state | Inactive (`active: false`) |
| Trigger | Daily 6 PM schedule |
| External services represented | SerpAPI search endpoints and Slack |
| Processing | Two HTTP search branches → merge → code-based digest formatting → Slack post |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

At the configured daily time, two HTTP requests retrieve job-search and AI-news results from SerpAPI. A Merge node combines the branches, a Code node formats the digest, and the Slack node posts the resulting message.

### Configuration and safety review

Set the intended time zone and schedule, configure the SerpAPI key and Slack connection, and replace the target workspace/channel. Review query terms, result limits, API quotas, empty-result behaviour, message length and duplicate posting. Test with mock or low-volume search responses before enabling the schedule. The workflow is a search-and-digest example; it does not verify job listings or news claims independently.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Slack-27364b?style=for-the-badge&logo=slack&logoColor=white" alt="Slack"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/SerpAPI-27364b?style=for-the-badge&logo=serpapi&logoColor=white" alt="SerpAPI"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Merge-FF6D5A?style=flat-square" alt="Merge"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Slack-FF6D5A?style=flat-square" alt="Slack">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)