<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/website-uptime-monitor-telegram-alerts/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# Website Uptime Monitor & Telegram Alerts

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Monitor website uptime and get Telegram alerts only when a site goes down or recovers workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Website availability checks, state-change detection, Telegram alerts and daily summary.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/website-uptime-monitor-telegram-alerts/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/website-uptime-monitor-telegram-alerts.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Website availability checks, state-change detection, Telegram alerts and daily summary.

- **Source:** reviewed n8n backup archive
- **Nodes:** 19
- **Release:** documentation package; import JSON remains gated on final sanitization review.

## Setup
1. Use a separate n8n test workspace.
2. Reconnect credentials inside n8n.
3. Replace account-specific IDs, URLs and destinations with test values.
4. Test all important branches with synthetic records before activation.

## Notes
Replace monitored URLs and chat destinations with your own test configuration.

Static review is not runtime certification.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download website-uptime-monitor-telegram-alerts.zip](../../../../downloads/n8n-workflows/website-uptime-monitor-telegram-alerts.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->
