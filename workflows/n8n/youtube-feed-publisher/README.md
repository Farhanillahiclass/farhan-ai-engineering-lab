<p align="center"><a href="./youtube-feed-publisher.zip"><img src="https://img.shields.io/badge/Download-Workflow%20ZIP-0F766E?style=for-the-badge&logo=n8n&logoColor=white" alt="Download youtube-feed-publisher workflow ZIP"></a> <a href="../../README.md"><img src="https://img.shields.io/badge/←-All%20Workflows-334155?style=for-the-badge" alt="All workflows"></a></p>

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/youtube-feed-publisher/workflow.json?raw=1"><img src="https://img.shields.io/badge/Download-Workflow%20JSON-2563EB?style=for-the-badge&logo=n8n&logoColor=white" alt="Download workflow JSON"></a>
<a href="https://app.n8n.cloud/register"><img src="https://img.shields.io/badge/Open-n8n%20Cloud-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="Open n8n Cloud"></a>
</p>

> **Deployment note:** Import the JSON into your own n8n workspace, configure credentials and environment-specific values, then review and test each node with synthetic data before enabling the workflow. The public export is a starting point, not a turnkey deployment.

# YouTube AI Feed Publisher

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

## Workflow architecture

<p align="center"><img src="./workflow-architecture.svg" alt="youtube workflow architecture generated from exported n8n JSON" width="100%"></p>

<sub>Static representation of the exported node graph and its main-output connections. It does not represent a live execution trace.</sub>

<!-- N8N-CARD-START -->
<table>
<tr><td>
<h3>Workflow snapshot</h3>
<p>YouTube-related feed/content handling with configured publishing or notification branches.</p>
<p><strong>Platform:</strong> n8n</p>
<p><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/youtube-feed-publisher/workflow.json?raw=1">Download workflow JSON</a> · <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/blob/main/workflows/n8n/youtube-feed-publisher/youtube-feed-publisher.zip?raw=1">Download ZIP package</a> · <a href="https://app.n8n.cloud/register">Open n8n Cloud</a></p>
<p><sub>Static review and documentation only; this card does not claim live execution or production readiness.</sub></p>
</td></tr>
</table>
<!-- N8N-CARD-END -->


YouTube-related feed/content handling with configured publishing or notification branches.

- **Source:** reviewed n8n backup archive
- **Nodes:** 8
- **Release:** workflow JSON and ZIP are present in this collection. The export is inactive; the publishing HTTP contract and credentials require verification.

## Setup
Use a separate n8n test workspace, reconnect credentials inside n8n, replace private configuration, and test with synthetic data before activation.

## Notes
Secondary candidate; confirm channel permissions and media rights.

Static review is not runtime certification.

## Package security note

Authorization headers were replaced with placeholders.
Configure your own credentials securely in n8n before testing.

<!-- N8N-ZIP-DOWNLOADS-START -->
## Download workflow

[Download youtube-feed-publisher.zip](./youtube-feed-publisher.zip)

Configure credentials securely in your n8n instance.
<!-- N8N-ZIP-DOWNLOADS-END -->



## Technical inventory from the public export

| Item | Static finding |
|---|---|
| Workflow nodes | 8 |
| Activation state | Inactive (active: false) |
| Triggers | Two daily schedule triggers |
| Sources/services represented | One RSS feed, GitHub AI repository API requests and YouTube publishing HTTP requests |
| Credential bindings | No n8n credential binding objects are embedded in the exported nodes |

### Main execution paths

One scheduled path reads an AI-related RSS feed, formats the item into a post payload and sends it to a YouTube publishing HTTP endpoint. A second scheduled path fetches AI repositories from GitHub, formats a repository post and sends it through a second YouTube publishing request. Code nodes handle payload formatting.

### Configuration and safety review

Inspect the YouTube publishing endpoint and authentication requirements, replace placeholder authorization values with credentials stored securely in n8n, and verify the API contract before use. Review title/description limits, duplicate detection, upload/media requirements, publishing visibility and schedule timezone. Check RSS and GitHub API rate limits and ensure repository descriptions are accurately attributed. Confirm that the workflow is intended to publish the correct media type; a text payload alone may not satisfy YouTube upload requirements. Test both branches against a mock endpoint before enabling either schedule.

## n8n platform & integration logos

<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-27364b?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/RSS-27364b?style=for-the-badge&logo=rss&logoColor=white" alt="RSS"></a> <a href="https://n8n.io/"><img src="https://img.shields.io/badge/YouTube-27364b?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>

These logos identify the automation platform and external services represented in the exported workflow. The workflow JSON remains the source of truth for the actual node configuration.

## Core n8n nodes

<img src="https://img.shields.io/badge/Schedule-Trigger-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Schedule Trigger"> <img src="https://img.shields.io/badge/RSS-Feed-Read-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="RSS Feed Read"> <img src="https://img.shields.io/badge/Code-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="Code"> <img src="https://img.shields.io/badge/HTTP-Request-n8n%20node-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="HTTP Request">

## Connect and support

- [Star the complete automation collection](https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers)
- [Follow Muhammad Farhan on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Collection repository](https://github.com/Farhanillahiclass/farhan-ai-engineering-lab)

## Connect and support


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)
