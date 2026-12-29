# n8n Workflows

17 selected workflow projects. Each folder contains its workflow JSON, README, architecture visual, workflow card and downloadable ZIP.

| Workflow | Open folder | JSON export | Download |
|---|---|---|---|
| ai content publishing approval | [Open](./n8n/ai-content-publishing-approval/) | [JSON](./n8n/ai-content-publishing-approval/workflow.json) | [ZIP](./n8n/ai-content-publishing-approval/ai-content-publishing-approval.zip) |
| ai lead research outreach | [Open](./n8n/ai-lead-research-outreach/) | [JSON](./n8n/ai-lead-research-outreach/workflow.json) | [ZIP](./n8n/ai-lead-research-outreach/ai-lead-research-outreach.zip) |
| autonomous outreach intelligence | [Open](./n8n/autonomous-outreach-intelligence/) | [JSON](./n8n/autonomous-outreach-intelligence/workflow.json) | [ZIP](./n8n/autonomous-outreach-intelligence/autonomous-outreach-intelligence.zip) |
| b2b lead enrichment engine | [Open](./n8n/b2b-lead-enrichment-engine/) | [JSON](./n8n/b2b-lead-enrichment-engine/workflow.json) | [ZIP](./n8n/b2b-lead-enrichment-engine/b2b-lead-enrichment-engine.zip) |
| building materials store management | [Open](./n8n/building-materials-store-management/) | [JSON](./n8n/building-materials-store-management/workflow.json) | [ZIP](./n8n/building-materials-store-management/building-materials-store-management.zip) |
| crm weekly sales intelligence | [Open](./n8n/crm-weekly-sales-intelligence/) | [JSON](./n8n/crm-weekly-sales-intelligence/workflow.json) | [ZIP](./n8n/crm-weekly-sales-intelligence/crm-weekly-sales-intelligence.zip) |
| cv job hunter v2 | [Open](./n8n/cv-job-hunter-v2/) | [JSON](./n8n/cv-job-hunter-v2/workflow.json) | [ZIP](./n8n/cv-job-hunter-v2/cv-job-hunter-v2.zip) |
| daily evening slack digest | [Open](./n8n/daily-evening-slack-digest/) | [JSON](./n8n/daily-evening-slack-digest/workflow.json) | [ZIP](./n8n/daily-evening-slack-digest/daily-evening-slack-digest.zip) |
| healthcare provider matching | [Open](./n8n/healthcare-provider-matching/) | [JSON](./n8n/healthcare-provider-matching/workflow.json) | [ZIP](./n8n/healthcare-provider-matching/healthcare-provider-matching.zip) |
| mrs live student lead generation | [Open](./n8n/mrs-live-student-lead-generation/) | [JSON](./n8n/mrs-live-student-lead-generation/workflow.json) | [ZIP](./n8n/mrs-live-student-lead-generation/mrs-live-student-lead-generation.zip) |
| mrs multiplatform ai campaign publisher | [Open](./n8n/mrs-multiplatform-ai-campaign-publisher/) | [JSON](./n8n/mrs-multiplatform-ai-campaign-publisher/workflow.json) | [ZIP](./n8n/mrs-multiplatform-ai-campaign-publisher/mrs-multiplatform-ai-campaign-publisher.zip) |
| mrs platform tech bot hub | [Open](./n8n/mrs-platform-tech-bot-hub/) | [JSON](./n8n/mrs-platform-tech-bot-hub/workflow.json) | [ZIP](./n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub.zip) |
| next apply native telegram engine | [Open](./n8n/next-apply-native-telegram-engine/) | [JSON](./n8n/next-apply-native-telegram-engine/workflow.json) | [ZIP](./n8n/next-apply-native-telegram-engine/next-apply-native-telegram-engine.zip) |
| palestine history daily publisher | [Open](./n8n/palestine-history-daily-publisher/) | [JSON](./n8n/palestine-history-daily-publisher/workflow.json) | [ZIP](./n8n/palestine-history-daily-publisher/palestine-history-daily-publisher.zip) |
| rss lead monitor telegram bot hub | [Open](./n8n/rss-lead-monitor-telegram-bot-hub/) | [JSON](./n8n/rss-lead-monitor-telegram-bot-hub/workflow.json) | [ZIP](./n8n/rss-lead-monitor-telegram-bot-hub/rss-lead-monitor-telegram-bot-hub.zip) |
| website uptime monitor telegram alerts | [Open](./n8n/website-uptime-monitor-telegram-alerts/) | [JSON](./n8n/website-uptime-monitor-telegram-alerts/workflow.json) | [ZIP](./n8n/website-uptime-monitor-telegram-alerts/website-uptime-monitor-telegram-alerts.zip) |
| youtube feed publisher | [Open](./n8n/youtube-feed-publisher/) | [JSON](./n8n/youtube-feed-publisher/workflow.json) | [ZIP](./n8n/youtube-feed-publisher/youtube-feed-publisher.zip) |

## Add a future workflow

1. Create `workflows/n8n/<workflow-name>/`.
2. Add `README.md`, sanitized `workflow.json`, `workflow-architecture.svg` and `workflow-card.svg`.
3. Add screenshots only when they are genuine and sanitized.
4. Run `python scripts/validate-n8n-exports.py`.
5. Run `python scripts/build-audit-n8n-zips.py`.
6. Add one row to this index.

Never commit credentials, tokens, private webhook URLs or real customer data. Test with dummy data in a separate n8n workspace.

[Publishing guide](../docs/N8N-WORKFLOW-PUBLISHING.md) · [Back to AI Engineering Lab](../README.md)
