<p align="center"><a href="./b2b-lead-enrichment-engine.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download b2b-lead-enrichment-engine workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/b2b-lead-enrichment-engine/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# B2B Lead Enrichment Engine

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="B2B Lead Enrichment Engine (Async Scraper + Ollama + Jira + WAHA) workflow architecture generated from the exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Company and decision-maker enrichment with supporting scraping/research services.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/b2b-lead-enrichment-engine/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/b2b-lead-enrichment-engine/b2b-lead-enrichment-engine.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Company and decision-maker enrichment with supporting scraping/research services.

- **Source:** reviewed n8n backup archive
- **Nodes:** 23
- **Release:** sanitized workflow JSON and ZIP are present in this collection. The export is inactive and requires local-service configuration and testing before use.

## Setup
1. Use a separate n8n test workspace.
2. Reconnect credentials inside n8n.
3. Replace account-specific IDs, URLs and destinations with test values.
4. Test all important branches with synthetic records before activation.

## Notes
Review provider terms, self-hosted dependencies and contact-data safeguards.

Static review is not runtime certification.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 23, including 5 sticky notes |
| Activation state | Inactive (`active: false`) |
| Entry point | n8n form trigger |
| Local services referenced by node names | Maps scraper (:8080), SearXNG (:8081), Email Sleuth (:8787), Reacher SMTP verification (:8082), Ollama and WAHA (:3000) |
| Other integration | Jira task creation |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

1. A lead-search form starts the workflow and submits the search request.
2. HTTP requests start and poll the maps scraping job; the resulting CSV is downloaded and parsed.
3. Code nodes filter records with valid websites and extract normalized company domains.
4. Further HTTP requests query SearXNG for decision-maker information and Email Sleuth for an email address.
5. Reacher checks the email address; only records meeting the configured verification condition continue.
6. Local Ollama generates an icebreaker, and the workflow parses its JSON response.
7. Jira receives a sales task and WAHA sends an alert.

### Configuration and safety review

This design depends on several separately hosted local services and their exact network addresses, API contracts and availability. Confirm each service is installed, reachable from n8n, secured and version-compatible. Do not expose scraper, search, email-verification, Ollama or WAHA endpoints publicly without authentication and network controls. Review provider terms, personal-data handling, email consent and retention. Test each service independently with synthetic records before running the complete chain.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Jira-27364b?style=for-the-badge&logo=jira&logoColor=white" alt="Jira"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Ollama-27364b?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/WhatsApp-27364b?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Form_Trigger-FF6D5A?style=flat-square" alt="Form Trigger"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Wait-FF6D5A?style=flat-square" alt="Wait"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Extract_From_File-FF6D5A?style=flat-square" alt="Extract From File"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Jira-FF6D5A?style=flat-square" alt="Jira">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)