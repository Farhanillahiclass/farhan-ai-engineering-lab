# Curated n8n Portfolio — Selected Workflows

This is the curated public showcase list based on the recovered backup and the user-designated latest archive. It intentionally excludes duplicate versions, helper-only workflows, empty shells, and unreviewed raw exports.

## Tier 1 — Main portfolio projects

| Project title | Authoritative source | Why selected | Public release state |
|---|---|---|---|
| [RSS Lead Monitor & Telegram Bot Hub](../projects/rss-lead-monitor-telegram-bot-hub/README.md) | [Generated cover](./covers/rss-lead-monitor-v6.webp) · palestine_latest.zip / RSS Lead Monitor & Telegram Bot Hub (8).json | Broad monitoring, lead scoring, Telegram bot, callback routes, telemetry and error handling; 86 nodes | Static review and execution evidence documented; security remediation still required |
| Autonomous Outreach Intelligence & Campaign Orchestrator ([cover](./covers/autonomous-outreach.svg)) | recovered_workflows.zip / 23__Autonomous_Outreach_Intellige.json | Advanced outreach architecture; discovery, research, approval, send safety, unsubscribe/bounce/reply events, analytics | Candidate; deep privacy/security review required |
| Building Materials Store Management ([cover](./covers/building-materials-store.svg)) | recovered_workflows.zip / 6_Building_Material_store_Manage.json | End-to-end stock, order, restock, invoice, notifications and error handling; 42 nodes | Candidate; environment and order-data review required |
| CV Job Hunter V2 ([cover](./covers/cv-job-hunter.svg)) | recovered_workflows.zip / 18_CV_Job_Hunter_v2_-_Remote_Jobs.json | CV parsing, job aggregation, matching, tracking and notifications; 30 nodes | Candidate; personal data sanitization required |
| MRS Live Student Lead Generation & Outreach ([cover](./covers/mrs-student-leads.svg)) | recovered_workflows.zip / 25_MRS_Live_Student_Lead_Gen_&_Em.json | MRS content discovery, student research, email preparation, sending and logging; 25 nodes | Candidate; consent, contact data and outreach safeguards required |
| B2B Lead Enrichment Engine ([cover](./covers/b2b-lead-enrichment.svg)) | recovered_workflows.zip / 21_B2B_Lead_Enrichment_Engine_(As.json | Multi-stage company, decision-maker and email verification pipeline; 23 nodes | Candidate; self-hosted service and contact-data safeguards required |
| AI Content Publishing & Approval Workflow ([cover](./covers/ai-content-publishing.svg)) | palestine_latest.zip / AI Content Publishing Workflow for Directory & Social.json | Approval-gated AI copy, guardrails, publishing dispatch and audit telemetry; 22 nodes | Candidate; provider credentials and publishing destinations need review |
| MRS Platform Tech — Full Bot Hub & Monitor ([cover](./covers/mrs-platform-bot-hub.svg)) | palestine_latest.zip / MRS Platform Tech — Full Bot Hub & Monitor (1).json | MRS website/LMS monitoring, lead tracking, Telegram bot and callback routes; 21 nodes | Screenshot evidence exists; latest source selected |
| CRM Weekly Sales Intelligence & Digest ([cover](./covers/crm-sales-intelligence.svg)) | palestine_latest.zip / CRM Weekly Sales Intelligence & Digest.json | HubSpot pipeline digest, stage mix, forecast and audit reporting; 20 nodes | Candidate; CRM IDs and sample data must be sanitized |
| Palestine History Daily Publisher ([cover](./covers/palestine-history-publisher.svg)) | palestine_latest.zip / Palestine History Daily Post.json | Research, caption generation, image generation, review/preview and scheduled/manual delivery; 19 nodes | Correct latest source selected; human fact-check and image-rights review required |
| MRS Multi-Platform AI Campaign Publisher ([cover](./covers/mrs-multiplatform-publisher.svg)) | recovered_workflows.zip / 1_MRS_Official_-_2._Multi-Platfo.json | AI ad copy with platform-specific delivery branches and unified audit report; 19 nodes | Candidate; publishing credentials and platform compliance required |
| Website Uptime Monitor & Telegram Alerts ([cover](./covers/website-uptime-monitor.svg)) | recovered_workflows.zip / 9_Monitor_website_uptime_and_get.json | Multi-site monitoring, state-change alerts and daily summary; 19 nodes | Candidate; monitored URLs and alert configuration need sanitization |

## Tier 2 — Secondary projects

| Project title | Authoritative source | Selection note |
|---|---|---|
| Next Apply — Native Telegram Opportunity Engine ([cover](./covers/next-apply-telegram.svg)) | recovered_workflows.zip / 12_Next_Apply_-_Native_Telegram_E.json | Prefer over smaller WhatsApp variant; RSS opportunity aggregation, scoring, dedupe and Telegram digest |
| UK Hotel Groups Research & Enrichment ([cover](./covers/hotel-groups-enrichment.svg)) | recovered_workflows.zip / 22_UK_Hotel_Groups_Gemini_+_Crawl.json | Prefer this 12-node version over older 7-node Hotel Groups Enrichment draft |
| Daily Evening Digest for Slack ([cover](./covers/daily-slack-digest.svg)) | recovered_workflows.zip / 3_Daily_Evening_Digest_Slack.json | Keep main 6-node workflow; error handler and channel helper are supporting subflows |
| YouTube AI Feed Publisher ([cover](./covers/youtube-feed-publisher.svg)) | recovered_workflows.zip / 14_youtube.json | Two publishing branches; include after reviewing channel configuration and media rights |
| Healthcare Provider Matching & Ranking Engine ([cover](./covers/healthcare-provider-matching.svg)) | palestine_latest.zip / Healthcare Provider Matching & Ranking Engine.json | Technically distinct; showcase only with synthetic demo data and clear non-clinical positioning |

## Duplicate and source decisions

- Palestine: use only the exact 19-node palestine_latest.zip export as current source. Do not publish the older 18-node Real Photos variant as a second project. The older 19-node Hugging Face backup is historical.
- MRS Bot Hub: use the 21-node latest archive export, not the older 18-node review source.
- Next Apply: use Native Telegram as primary; do not showcase the overlapping WhatsApp version separately.
- Hotel Groups: prefer the 12-node UK Hotel Groups Gemini + Crawl4AI + Sleuth Loop over the older 7-node enrichment draft.
- Building Materials: keep the 42-node main workflow; the 2-node material sub-workflow is supporting only.
- Slack Digest: keep the main 6-node workflow; helper and error handler are supporting only.
- MRS student outreach: prefer the 25-node Live Student Lead Gen workflow over the overlapping 22-node Student Outreach variant unless later runtime evidence shows otherwise.
- Empty JSON shells and manifest-only files are excluded.
- The 12-node AI-Powered Lead Research workflow is not the same artifact as the previously reviewed 71-node Task 2 export; do not mix their reviews.

## Video and social references

The eight YouTube URLs and one LinkedIn URL supplied by the user are recorded separately in the external-references README. Their exact project mapping is not yet verified. Do not attach them to a workflow based on guesswork.

## Release policy

The curated list is a selection decision, not a claim that every raw JSON is safe to publish. Before an export is committed:
1. remove credentials, tokens, private IDs, personal data and environment-specific values;
2. replace account-specific configuration with safe placeholders;
3. inspect webhook authentication, URL fetching, outbound requests and external dispatch;
4. validate node references and connections;
5. import into a separate n8n test workspace and capture real execution evidence;
6. publish only the sanitized export and a clear setup guide.

No original backup files were modified or deleted.
