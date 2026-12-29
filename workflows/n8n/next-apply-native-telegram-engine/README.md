<p align="center"><a href="./next-apply-native-telegram-engine.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-0F766E?style=for-the-badge" alt="Download next-apply-native-telegram-engine workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/next-apply-native-telegram-engine/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# Next Apply — Native Telegram Opportunity Engine

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="Next Apply - Native Telegram Engine workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>RSS opportunity collection, keyword relevance scoring, deduplication and Telegram digest.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/next-apply-native-telegram-engine/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/next-apply-native-telegram-engine/next-apply-native-telegram-engine.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


RSS opportunity collection, keyword relevance scoring, deduplication and Telegram digest.

- **Source:** reviewed n8n backup archive
- **Nodes:** 17
- **Release:** workflow JSON and ZIP are present in this collection. The export is inactive and requires feed, scoring and Telegram configuration.

## Setup
Use a separate n8n test workspace, reconnect credentials inside n8n, replace private configuration, and test with synthetic data before activation.

## Notes
Native Telegram is preferred over the overlapping WhatsApp variant. Scores are heuristic relevance signals, not probabilities.

Static review is not runtime certification.





## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 17 |
| Activation state | Inactive (active: false) |
| Triggers | Three-times-daily schedule and manual test trigger |
| Sources/services represented | Six RSS feeds, RemoteOK HTTP endpoint and native Telegram nodes |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution path

The workflow reads feeds for scholarships, opportunities, remote work and AI-related learning/jobs, fetches RemoteOK data, merges the feed results, and runs Code-node formatting, relevance scoring and deduplication. Items are looped and converted into Telegram posts; a wait node acts as a rate-limit guard, and a batch summary is sent at the end.

### Configuration and safety review

Verify each RSS URL, feed availability, item date parsing, scoring weights, deduplication key, batch size and Telegram destination. The score is a heuristic relevance signal, not a probability or guarantee that an opportunity is valid. Test empty feeds, malformed dates, repeated items, broken URLs and Telegram rate limits. Check opportunity deadlines and source links manually before acting on a listing.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/RSS-27364b?style=for-the-badge&logo=rss&logoColor=white" alt="RSS"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/Telegram-27364b?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/n8n_node-Schedule_Trigger-FF6D5A?style=flat-square" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/n8n_node-Manual_Trigger-FF6D5A?style=flat-square" alt="Manual Trigger"> <img src="https://img.shields.io/badge/n8n_node-RSS_Feed_Read-FF6D5A?style=flat-square" alt="RSS Feed Read"> <img src="https://img.shields.io/badge/n8n_node-HTTP_Request-FF6D5A?style=flat-square" alt="HTTP Request"> <img src="https://img.shields.io/badge/n8n_node-Merge-FF6D5A?style=flat-square" alt="Merge"> <img src="https://img.shields.io/badge/n8n_node-Code-FF6D5A?style=flat-square" alt="Code"> <img src="https://img.shields.io/badge/n8n_node-Split_In_Batches-FF6D5A?style=flat-square" alt="Split In Batches"> <img src="https://img.shields.io/badge/n8n_node-Telegram-FF6D5A?style=flat-square" alt="Telegram"> <img src="https://img.shields.io/badge/n8n_node-Wait-FF6D5A?style=flat-square" alt="Wait">

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)