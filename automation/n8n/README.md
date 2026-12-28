# Selected n8n Automation Workflows

This directory documents selected projects from the user's n8n backup archives. The authoritative archive and version are recorded for each project. Raw workflow exports are not published until sanitized and validated.

## Primary portfolio shortlist

| # | Workflow | Authoritative source | Status |
|---|---|---|---|
| 1 | RSS Lead Monitor & Telegram Bot Hub V6 | `palestine_latest.zip → New folder/RSS Lead Monitor & Telegram Bot Hub (8).json` | Latest execution screenshot shows Succeeded; static security fixes remain |
| 2 | AI Lead Research & Personalized Outreach | `recovered_workflows.zip → 27_AI-Powered_Lead_Research_&_Per...` plus earlier reviewed Drive export where applicable | Static review completed; runtime evidence pending |
| 3 | CV Job Hunter V2 | `recovered_workflows.zip → 18_CV_Job_Hunter_v2_-_Remote_Jobs.json` | Static review completed; private config cleanup required |
| 4 | Palestine History Daily Post | `palestine_latest.zip → New folder/Palestine History Daily Post.json` | Correct latest source selected; 19 nodes; runtime validation pending |
| 5 | Next Apply — Native Telegram Engine | `recovered_workflows.zip → 12_Next_Apply_-_Native_Telegram_E.json` | 17-node preferred Telegram version; runtime validation pending |
| 6 | MRS Platform Tech — Full Bot Hub & Monitor | `palestine_latest.zip → New folder/MRS Platform Tech — Full Bot Hub & Monitor (1).json` | Latest 21-node source selected; screenshots show canvas and partial callback route |
| 7 | Daily Evening Digest Slack | `recovered_workflows.zip → 3_Daily_Evening_Digest_Slack.json` | 6-node static review; runtime evidence pending |
| 8 | UK Hotel Groups Enrichment | `recovered_workflows.zip → 22_UK_Hotel_Groups_Gemini_+_Crawl.json` | 12-node backup variant; reconcile with 7-node Drive version before release |

## Individual reviews
- [RSS Lead Monitor V6 hardening guide](security/rss-lead-monitor-v6-hardening.md)
- [AI Lead Research & Personalized Outreach](reviews/task-2-ai-lead-research-outreach-review.md)
- [CV Job Hunter V2](reviews/cv-job-hunter-v2-review.md)
- [Palestine History Daily Post — latest source](reviews/palestine-history-daily-post-review.md)
- [Next Apply — Native Telegram Engine](reviews/next-apply-native-telegram-review.md)
- [MRS Platform Tech — Full Bot Hub & Monitor — latest source](reviews/mrs-platform-tech-bot-hub-review.md)
- [Daily Evening Digest Slack](reviews/daily-evening-digest-slack-review.md)
- [Hotel Groups Enrichment](reviews/hotel-groups-enrichment-review.md)

## Additional archive projects for later portfolio selection
- AI Content Publishing Workflow for Directory & Social — 22 nodes.
- CRM Weekly Sales Intelligence & Digest — 20 nodes.
- Healthcare Provider Matching & Ranking Engine — 16 nodes.
- Enterprise AI Lead Enrichment — 7-node webhook/agent/email workflow.
- B2B Lead Enrichment Engine — 23 nodes.
- Autonomous Outreach Intelligence — 40 nodes.
- Building Material Store Management — 42 nodes plus a helper sub-workflow.
- MRS Live Student Lead Generation & Email — 25 nodes.
- MRS Student Outreach — 22 nodes.
- MRS Official Multi-Platform — 19 nodes.
- Website Uptime Monitor — 19 nodes.
- MRS Cohort Group Auto-Add — 9 nodes.
- YouTube automation — 8 nodes.
- Other small helpers and manifests are inventoried in [the backup source map](../../audit/workflow-backup-source-map.md).

## Release requirements
- Remove tokens, credentials, personal identifiers, private chat IDs, private sheet IDs, client data and environment-specific settings.
- Import each selected export into a separate test workspace.
- Configure credentials and safe test destinations.
- Test success, empty-result, duplicate, error and callback paths as applicable.
- Capture execution-history screenshots and document exactly what was tested.
- Do not describe a workflow as production-ready based only on static JSON or a canvas screenshot.

## Important notes
- Static reviews are not runtime tests.
- The latest Palestine and MRS exports come from `palestine_latest.zip`; these supersede earlier variants.
- The RSS V6 execution screenshot records execution #133 as Succeeded in 18.665 seconds on 28 Dec 2026. This is evidence for that execution only, not all branches or security controls.
- The WhatsApp Next Apply variant is excluded from publication due to a credential-like token in its URL; rotate it if genuine.
- Video and LinkedIn URLs supplied with the MRS screenshots belong to different projects. Their individual project titles are not reliably identifiable from the URL-only references available here; they remain unassigned until verified.


## Curated portfolio selection

The duplicate-aware shortlist is maintained here:

- [Selected n8n portfolio workflows](./portfolio/selected-workflows.md)
- [Generated RSS Lead Monitor V6 cover](./portfolio/covers/rss-lead-monitor-v6.webp)

The list separates main portfolio projects from secondary examples and records the preferred source version for duplicates. Raw JSON exports are published only after credential, personal-data, webhook, URL-fetching, and configuration review. The list is not a runtime certification.


## Local sync

From the repository root in Git Bash, run:

```bash
bash scripts/sync-portfolio.sh
```

The script checks that the correct repository is open and stops if local changes are present. It then performs a fast-forward-only update from origin/main. It never resets or deletes local work.
