<p align="center"><a href="./website-uptime-monitor-telegram-alerts.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download website-uptime-monitor-telegram-alerts workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/website-uptime-monitor-telegram-alerts/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# Website Uptime Monitor & Telegram Alerts

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Monitor website uptime and get Telegram alerts only when a site goes down or recovers workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>Website availability checks, state-change detection, Telegram alerts and daily summary.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/website-uptime-monitor-telegram-alerts/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/website-uptime-monitor-telegram-alerts/website-uptime-monitor-telegram-alerts.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


Website availability checks, state-change detection, Telegram alerts and daily summary.

- **Source:** reviewed n8n backup archive
- **Nodes:** 19
- **Release:** workflow JSON and ZIP are present in this collection. The export is inactive and requires your monitored-site list and Telegram configuration.

## Setup
1. Use a separate n8n test workspace.
2. Reconnect credentials inside n8n.
3. Replace account-specific IDs, URLs and destinations with test values.
4. Test all important branches with synthetic records before activation.

## Notes
Replace monitored URLs and chat destinations with your own test configuration.

Static review is not runtime certification.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 19, including 7 sticky notes |
| Activation state | Inactive (active: false) |
| Triggers | Manual test, five-minute monitoring schedule and daily 9 AM summary schedule |
| Services represented | HTTP requests, n8n Data Table state storage and Telegram |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

The workflow defines a list of sites, performs HTTP status checks, compares current results with stored state and detects down/recovered transitions. Telegram sends alerts only for the detected state changes. A separate daily schedule builds and sends a status summary. The manual trigger supports a test path.

### Configuration and safety review

Replace the site list and Telegram destination, configure request timeouts and expected status codes, and inspect how redirects, TLS errors, DNS failures and slow responses are classified. Confirm the Data Table key and state-transition logic so a site does not generate repeated alerts on every polling cycle. Test site-up, site-down, recovery, timeout and empty-site-list scenarios with controlled endpoints. The export is inactive; monitoring and alert delivery have not been certified as live.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Manual_Trigger-FF6D5A?style=flat-square" alt="Manual Trigger"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Data_Table-FF6D5A?style=flat-square" alt="Data Table"> <img src="https://img.shields.io/badge/n8n_node-IF-FF6D5A?style=flat-square" alt="IF"> <img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)