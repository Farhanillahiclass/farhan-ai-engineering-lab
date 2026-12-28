<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/next-apply-native-telegram-engine/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# Next Apply — Native Telegram Opportunity Engine

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Next Apply - Native Telegram Engine workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>RSS opportunity collection, keyword relevance scoring, deduplication and Telegram digest.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/next-apply-native-telegram-engine/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/next-apply-native-telegram-engine.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


RSS opportunity collection, keyword relevance scoring, deduplication and Telegram digest.

- **Source:** reviewed n8n backup archive
- **Nodes:** 17
- **Release:** documentation package; import JSON remains gated on final sanitization review.

## Setup
Use a separate n8n test workspace, reconnect credentials inside n8n, replace private configuration, and test with synthetic data before activation.

## Notes
Native Telegram is preferred over the overlapping WhatsApp variant. Scores are heuristic relevance signals, not probabilities.

Static review is not runtime certification.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download next-apply-native-telegram-engine.zip](../../../../downloads/n8n-workflows/next-apply-native-telegram-engine.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->
