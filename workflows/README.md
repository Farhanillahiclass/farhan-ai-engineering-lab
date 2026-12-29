# n8n Automation Workflow Collection

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&logoColor=white&label=Star%20this%20collection&color=E3B341" alt="Star AI Engineering Collection"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&logoColor=white&label=Follow%20Farhan&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

This collection contains 17 n8n workflow exports covering business automation, AI-assisted research, CRM and lead operations, publishing, messaging and monitoring. Each dedicated workflow README is the technical guide and should explain the trigger, node sequence, data transformations, external services, credentials, inputs and outputs, setup, test procedure, failure handling, security considerations and known limitations. The JSON export is an inactive starting point, not proof of a working live integration.


## Export inventory and static checks

| Workflow | Nodes | Main focus |
|---|---:|---|
| AI Content Publishing Approval | 22 | Directory polling, Gemini drafting, Telegram approval and Meta dispatch |
| AI Lead Research & Outreach | 71 | Apollo discovery, Claude research, Gmail outreach and follow-ups |
| Autonomous Outreach Intelligence | 40 | Webhook orchestration, PostgreSQL and provider routing |
| B2B Lead Enrichment Engine | 23 | Local scraping, decision-maker search, email verification and Jira |
| Building Materials Store Management | 42 | Orders, stock, restocking, invoices and error handling |
| CRM Weekly Sales Intelligence | 20 | HubSpot pipeline metrics, Gemini summary and Gmail report |
| CV Job Hunter V2 | 30 | CV parsing, remote-job matching and digest delivery |
| Daily Evening Slack Digest | 6 | SerpAPI search, digest formatting and Slack |
| Healthcare Provider Matching | 16 | Intake validation, provider scoring and CRM dispatch |
| MRS Live Student Lead Generation | 25 | MRS programme discovery, profile research and outreach preparation |
| MRS Multi-Platform AI Campaign Publisher | 19 | Gemini copy and platform-specific publishing branches |
| MRS Platform Tech Bot Hub | 18 | Website/LMS monitoring, lead tracking and Telegram callbacks |
| Next Apply Native Telegram Engine | 17 | RSS/RemoteOK collection, scoring and Telegram digests |
| Palestine History Daily Publisher | 19 | Research, caption drafting, review and publishing |
| RSS Lead Monitor Telegram Bot Hub | 86 | Feed monitoring, lead intelligence, Telegram commands and operations |
| Website Uptime Monitor Telegram Alerts | 19 | HTTP checks, state transitions and Telegram alerts |
| YouTube Feed Publisher | 8 | RSS/GitHub content formatting and YouTube HTTP publishing paths |

**Static export review:** all 17 JSON files (481 nodes total) parsed successfully; all are inactive; node names and IDs are unique within each workflow; no dangling connection targets were found; and no n8n credential-binding objects are embedded in the exported nodes. These checks do not prove that API credentials, endpoints, node versions, data schemas or live executions work. Review each workflow README before importing.


<p align="center"><img src="https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"> <img src="https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white" alt="Telegram"> <img src="https://img.shields.io/badge/Slack-4A154B?style=flat-square&logo=slack&logoColor=white" alt="Slack"> <img src="https://img.shields.io/badge/Google%20Sheets-34A853?style=flat-square&logo=googlesheets&logoColor=white" alt="Google Sheets"> <img src="https://img.shields.io/badge/YouTube-FF0000?style=flat-square&logo=youtube&logoColor=white" alt="YouTube"></p>

---

### 📝 AI Content Publishing Approval

<a href="./n8n/ai-content-publishing-approval/"><img src="./n8n/ai-content-publishing-approval/workflow-card.svg" alt="AI Content Publishing Approval workflow card" width="720"></a>

Scheduled directory polling, deduplication, Gemini copy drafting, Telegram approval routing, Meta dispatch and audit/error notifications.

<sub>Content · Approval</sub>

[Open workflow](./n8n/ai-content-publishing-approval/) · [JSON](./n8n/ai-content-publishing-approval/workflow.json) · [📦 Download ZIP](./n8n/ai-content-publishing-approval/ai-content-publishing-approval.zip)

---

### 🎯 AI Lead Research & Outreach

<a href="./n8n/ai-lead-research-outreach/"><img src="./n8n/ai-lead-research-outreach/workflow-card.svg" alt="AI Lead Research & Outreach workflow card" width="720"></a>

Four-lane workflow: Apollo discovery/enrichment, Claude research and drafts, human-approved Gmail outreach, reply classification and scheduled follow-ups.

<sub>AI · Sales</sub>

[Open workflow](./n8n/ai-lead-research-outreach/) · [JSON](./n8n/ai-lead-research-outreach/workflow.json) · [📦 Download ZIP](./n8n/ai-lead-research-outreach/ai-lead-research-outreach.zip)

---

### 🧠 Autonomous Outreach Intelligence

<a href="./n8n/autonomous-outreach-intelligence/"><img src="./n8n/autonomous-outreach-intelligence/workflow-card.svg" alt="Autonomous Outreach Intelligence workflow card" width="720"></a>

Webhook-based orchestration for lead intake, research, human review, sending safety, unsubscribe/bounce/reply events, PostgreSQL and provider routing.

<sub>AI Agents</sub>

[Open workflow](./n8n/autonomous-outreach-intelligence/) · [JSON](./n8n/autonomous-outreach-intelligence/workflow.json) · [📦 Download ZIP](./n8n/autonomous-outreach-intelligence/autonomous-outreach-intelligence.zip)

---

### 🏢 B2B Lead Enrichment Engine

<a href="./n8n/b2b-lead-enrichment-engine/"><img src="./n8n/b2b-lead-enrichment-engine/workflow-card.svg" alt="B2B Lead Enrichment Engine workflow card" width="720"></a>

Form-triggered local scraping, company-domain extraction, decision-maker search, email discovery/verification, Ollama icebreaker, Jira task and WhatsApp alert.

<sub>B2B · CRM</sub>

[Open workflow](./n8n/b2b-lead-enrichment-engine/) · [JSON](./n8n/b2b-lead-enrichment-engine/workflow.json) · [📦 Download ZIP](./n8n/b2b-lead-enrichment-engine/b2b-lead-enrichment-engine.zip)

---

### 🏗️ Building Materials Store Management

<a href="./n8n/building-materials-store-management/"><img src="./n8n/building-materials-store-management/workflow-card.svg" alt="Building Materials Store Management workflow card" width="720"></a>

Order webhooks, stock checks/deduction, Google Sheets inventory/audit, invoice and WhatsApp/Gmail notifications, restock sub-workflow and error handling.

<sub>Operations</sub>

[Open workflow](./n8n/building-materials-store-management/) · [JSON](./n8n/building-materials-store-management/workflow.json) · [📦 Download ZIP](./n8n/building-materials-store-management/building-materials-store-management.zip)

---

### 📊 CRM Weekly Sales Intelligence

<a href="./n8n/crm-weekly-sales-intelligence/"><img src="./n8n/crm-weekly-sales-intelligence/workflow-card.svg" alt="CRM Weekly Sales Intelligence workflow card" width="720"></a>

Monday HubSpot deal collection, deduplication, stage/forecast metrics, Gemini summary, Gmail report and public FX/holiday context.

<sub>CRM · Analytics</sub>

[Open workflow](./n8n/crm-weekly-sales-intelligence/) · [JSON](./n8n/crm-weekly-sales-intelligence/workflow.json) · [📦 Download ZIP](./n8n/crm-weekly-sales-intelligence/crm-weekly-sales-intelligence.zip)

---

### 💼 CV Job Hunter v2

<a href="./n8n/cv-job-hunter-v2/"><img src="./n8n/cv-job-hunter-v2/workflow-card.svg" alt="CV Job Hunter v2 workflow card" width="720"></a>

CV upload and Ollama profile parsing, Remotive/RemoteOK job search, match scoring, Sheets tracking and Telegram/Gmail digests.

<sub>Career Automation</sub>

[Open workflow](./n8n/cv-job-hunter-v2/) · [JSON](./n8n/cv-job-hunter-v2/workflow.json) · [📦 Download ZIP](./n8n/cv-job-hunter-v2/cv-job-hunter-v2.zip)

---

### 🌙 Daily Evening Slack Digest

<a href="./n8n/daily-evening-slack-digest/"><img src="./n8n/daily-evening-slack-digest/workflow-card.svg" alt="Daily Evening Slack Digest workflow card" width="720"></a>

Daily SerpAPI job and AI-news searches, merged digest formatting and Slack delivery.

<sub>Slack · Reporting</sub>

[Open workflow](./n8n/daily-evening-slack-digest/) · [JSON](./n8n/daily-evening-slack-digest/workflow.json) · [📦 Download ZIP](./n8n/daily-evening-slack-digest/daily-evening-slack-digest.zip)

---

### 🏥 Healthcare Provider Matching

<a href="./n8n/healthcare-provider-matching/"><img src="./n8n/healthcare-provider-matching/workflow-card.svg" alt="Healthcare Provider Matching workflow card" width="720"></a>

Patient-intake validation, provider filtering/scoring, Gemini match reasoning, CRM/dashboard dispatch, Telegram alert and audit paths.

<sub>Healthcare</sub>

[Open workflow](./n8n/healthcare-provider-matching/) · [JSON](./n8n/healthcare-provider-matching/workflow.json) · [📦 Download ZIP](./n8n/healthcare-provider-matching/healthcare-provider-matching.zip)

---

### 🎓 MRS Student Lead Generation

<a href="./n8n/mrs-live-student-lead-generation/"><img src="./n8n/mrs-live-student-lead-generation/workflow-card.svg" alt="MRS Student Lead Generation workflow card" width="720"></a>

MRS programme discovery, GitHub/web student search, Firecrawl profile extraction, email filtering, Ollama drafting, Gmail outreach and Data Table logging.

<sub>Education · Leads</sub>

[Open workflow](./n8n/mrs-live-student-lead-generation/) · [JSON](./n8n/mrs-live-student-lead-generation/workflow.json) · [📦 Download ZIP](./n8n/mrs-live-student-lead-generation/mrs-live-student-lead-generation.zip)

---

### 📣 MRS Multi-Platform AI Campaign Publisher

<a href="./n8n/mrs-multiplatform-ai-campaign-publisher/"><img src="./n8n/mrs-multiplatform-ai-campaign-publisher/workflow-card.svg" alt="MRS Multi-Platform AI Campaign Publisher workflow card" width="720"></a>

Google Sheets campaign config, Gemini copy generation, per-channel enablement gates, WhatsApp/Instagram/Facebook/LinkedIn publishing, YouTube metadata and audit log.

<sub>AI · Publishing</sub>

[Open workflow](./n8n/mrs-multiplatform-ai-campaign-publisher/) · [JSON](./n8n/mrs-multiplatform-ai-campaign-publisher/workflow.json) · [📦 Download ZIP](./n8n/mrs-multiplatform-ai-campaign-publisher/mrs-multiplatform-ai-campaign-publisher.zip)

---

### 🤖 MRS Platform Tech Bot Hub

<a href="./n8n/mrs-platform-tech-bot-hub/"><img src="./n8n/mrs-platform-tech-bot-hub/workflow-card.svg" alt="MRS Platform Tech Bot Hub workflow card" width="720"></a>

MRS site/LMS polling, lead tracking, Telegram callback routing, confirmation updates, live-page fetch and bot-hub replies.

<sub>Telegram · Monitoring</sub>

[Open workflow](./n8n/mrs-platform-tech-bot-hub/) · [JSON](./n8n/mrs-platform-tech-bot-hub/workflow.json) · [📦 Download ZIP](./n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub.zip)

---

### ✈️ Next Apply Telegram Engine

<a href="./n8n/next-apply-native-telegram-engine/"><img src="./n8n/next-apply-native-telegram-engine/workflow-card.svg" alt="Next Apply Telegram Engine workflow card" width="720"></a>

Six RSS feeds plus RemoteOK, heuristic relevance scoring, deduplication, rate-limited Telegram posts and batch summary.

<sub>Telegram · Applications</sub>

[Open workflow](./n8n/next-apply-native-telegram-engine/) · [JSON](./n8n/next-apply-native-telegram-engine/workflow.json) · [📦 Download ZIP](./n8n/next-apply-native-telegram-engine/next-apply-native-telegram-engine.zip)

---

### 🕊️ Palestine History Daily Publisher

<a href="./n8n/palestine-history-daily-publisher/"><img src="./n8n/palestine-history-daily-publisher/workflow-card.svg" alt="Palestine History Daily Publisher workflow card" width="720"></a>

Gemini/Wikipedia research and caption drafting, structured parsing, image preparation, Telegram human review and publishing branches.

<sub>Research · Publishing</sub>

[Open workflow](./n8n/palestine-history-daily-publisher/) · [JSON](./n8n/palestine-history-daily-publisher/workflow.json) · [📦 Download ZIP](./n8n/palestine-history-daily-publisher/palestine-history-daily-publisher.zip)

---

### 📡 RSS Lead Monitor & Telegram Hub

<a href="./n8n/rss-lead-monitor-telegram-bot-hub/"><img src="./n8n/rss-lead-monitor-telegram-bot-hub/workflow-card.svg" alt="RSS Lead Monitor & Telegram Hub workflow card" width="720"></a>

Two RSS feeds, 86-node Telegram bot hub, lead scoring/tracking, Gemini intelligence, webhook authentication, telemetry and error handling.

<sub>RSS · Telegram</sub>

[Open workflow](./n8n/rss-lead-monitor-telegram-bot-hub/) · [JSON](./n8n/rss-lead-monitor-telegram-bot-hub/workflow.json) · [📦 Download ZIP](./n8n/rss-lead-monitor-telegram-bot-hub/rss-lead-monitor-telegram-bot-hub.zip)

---

### 🛰️ Website Uptime Monitor

<a href="./n8n/website-uptime-monitor-telegram-alerts/"><img src="./n8n/website-uptime-monitor-telegram-alerts/workflow-card.svg" alt="Website Uptime Monitor workflow card" width="720"></a>

Five-minute HTTP checks, stored site state, down/recovery transition detection and daily Telegram status summary.

<sub>Monitoring</sub>

[Open workflow](./n8n/website-uptime-monitor-telegram-alerts/) · [JSON](./n8n/website-uptime-monitor-telegram-alerts/workflow.json) · [📦 Download ZIP](./n8n/website-uptime-monitor-telegram-alerts/website-uptime-monitor-telegram-alerts.zip)

---

### ▶️ YouTube Feed Publisher

<a href="./n8n/youtube-feed-publisher/"><img src="./n8n/youtube-feed-publisher/workflow-card.svg" alt="YouTube Feed Publisher workflow card" width="720"></a>

Two daily paths for AI RSS and GitHub repository updates, formatting payloads and HTTP-based YouTube publishing endpoints.

<sub>YouTube · Automation</sub>

[Open workflow](./n8n/youtube-feed-publisher/) · [JSON](./n8n/youtube-feed-publisher/workflow.json) · [📦 Download ZIP](./n8n/youtube-feed-publisher/youtube-feed-publisher.zip)

---

## Add a workflow

Create a dedicated directory under `n8n/` and include a README, sanitised inactive JSON export, architecture visual and distinct workflow card. Validate the export and build its package locally:

```powershell
python scripts/validate-n8n-exports.py
python scripts/build-audit-n8n-zips.py
```

The ZIP is generated inside the workflow folder. Add one card to this page. Never publish credentials, private webhook URLs or real customer data.

[Publishing guide](../docs/N8N-WORKFLOW-PUBLISHING.md) · [Back to AI Engineering Collection](../README.md)
