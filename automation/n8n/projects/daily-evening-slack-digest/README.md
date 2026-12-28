<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/daily-evening-slack-digest/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# Daily Evening Digest for Slack

<p align="center"><a href="https://youtu.be/HcXO7-SIWKY"><img src="https://img.youtube.com/vi/HcXO7-SIWKY/hqdefault.jpg" alt="▶ Watch Daily Evening Digest for Slack demo" width="640"></a></p>
<p align="center"><strong>▶ Click the preview to watch the full demo on YouTube</strong></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Daily Evening Digest Slack workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Scheduled search and collection, digest formatting and Slack delivery.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/daily-evening-slack-digest/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/daily-evening-slack-digest.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a> · <a href="https://youtu.be/HcXO7-SIWKY">▶ Watch demo</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Scheduled search and collection, digest formatting and Slack delivery.

- **Source:** reviewed n8n backup archive
- **Nodes:** 6
- **Release:** documentation package; import JSON remains gated on final sanitization review.

## Setup
Use a separate n8n test workspace, reconnect credentials inside n8n, replace private configuration, and test with synthetic data before activation.

## Notes
Main digest selected; helper and error handler remain supporting workflows.

Static review is not runtime certification.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download daily-evening-slack-digest.zip](../../../../downloads/n8n-workflows/daily-evening-slack-digest.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->
