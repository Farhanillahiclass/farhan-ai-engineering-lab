<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/b2b-lead-enrichment-engine/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> Download this workflow's JSON only, then import it into your own n8n workspace. Connect your own credentials and review settings before activating it.

# B2B Lead Enrichment Engine

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="B2B Lead Enrichment Engine (Async Scraper + Ollama + Jira + WAHA) workflow architecture generated from the exported n8n JSON" width="100%"></p>

<sub>Static map of exported nodes and main-output connections; this is not a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Company and decision-maker enrichment with supporting scraping/research services.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/automation/n8n/projects/b2b-lead-enrichment-engine/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio/blob/main/downloads/n8n-workflows/b2b-lead-enrichment-engine.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Company and decision-maker enrichment with supporting scraping/research services.

- **Source:** reviewed n8n backup archive
- **Nodes:** 23
- **Release:** documentation package; import JSON remains gated on final sanitization review.

## Setup
1. Use a separate n8n test workspace.
2. Reconnect credentials inside n8n.
3. Replace account-specific IDs, URLs and destinations with test values.
4. Test all important branches with synthetic records before activation.

## Notes
Review provider terms, self-hosted dependencies and contact-data safeguards.

Static review is not runtime certification.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download b2b-lead-enrichment-engine.zip](../../../../downloads/n8n-workflows/b2b-lead-enrichment-engine.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->
