# n8n Backup Archive — Source Map

Last reviewed: 28 December 2026.

## Archive inventory

### recovered_workflows.zip
- 31 ZIP entries: one directory entry, 28 JSON files, one .n8n export and one .data file.
- Two JSON files are empty shells/manifests (0 nodes): AI Opportunities & Scholarship and MRS Internship Application Integration.
- The remaining JSON exports contain workflow structures and should be grouped by project, version and helper relationship before portfolio selection.

### palestine_latest.zip
- 7 ZIP entries: one directory entry and six JSON workflow exports.
- This is the user's authoritative latest archive for the Palestine History Daily Post workflow and the updated MRS Platform Tech Bot Hub.

## Authoritative source decisions

| Workflow | Selected source | Nodes | Decision |
|---|---|---:|---|
| Palestine History Daily Post | palestine_latest.zip → New folder/Palestine History Daily Post.json | 19 | Correct latest source designated by user. |
| MRS Platform Tech — Full Bot Hub & Monitor | palestine_latest.zip → New folder/MRS Platform Tech — Full Bot Hub & Monitor (1).json | 21 | Supersedes earlier 18-node review. |
| RSS Lead Monitor & Telegram Bot Hub | palestine_latest.zip → New folder/RSS Lead Monitor & Telegram Bot Hub (8).json | 86 | Latest source used for static security review and execution evidence documentation. |
| AI Content Publishing Workflow for Directory & Social | palestine_latest.zip → New folder/AI Content Publishing Workflow for Directory & Social.json | 22 | Additional candidate; approval and Meta publishing integration require review. |
| CRM Weekly Sales Intelligence & Digest | palestine_latest.zip → New folder/CRM Weekly Sales Intelligence & Digest.json | 20 | Additional candidate; contains CRM and sales reporting integrations. |
| Healthcare Provider Matching & Ranking Engine | palestine_latest.zip → New folder/Healthcare Provider Matching & Ranking Engine.json | 16 | Additional candidate; handle intake data as sensitive and test carefully. |

## Palestine version distinction

The recovered backup contains two different Palestine exports:
1. Palestine History Daily Post (Hugging Face) — 19 nodes, 15 connection groups.
2. Palestine History Daily Post (Real photos) — 18 nodes, 8 connection groups.

The latest archive contains Palestine History Daily Post.json with 19 nodes and 15 connection groups. Its node names and node-type counts align with the 19-node Hugging Face variant, but the JSON content is not byte-identical. Use the exact file in palestine_latest.zip as the authoritative source. Do not substitute the 18-node Real photos version.

The latest 19-node workflow contains topic retrieval, research/caption agent, Wikipedia search, structured parsing/fallback, image generation, Telegram personal preview, Telegram channel delivery, Gmail delivery, a manual Post Now trigger and a schedule trigger. This is a structural description, not proof that all paths execute successfully.

## Recovered backup — populated workflow inventory

| File (shortened where necessary) | Nodes | Classification |
|---|---:|---|
| 11 Next Apply — Detailed Realtime | 9 | Older/simpler Next Apply variant |
| 12 Next Apply — Native Telegram Engine | 17 | Preferred Next Apply Telegram workflow |
| 13 Next Apply — Interactive Onboarding | 3 | Helper/onboarding workflow |
| 14 YouTube | 8 | YouTube automation |
| 15 Enterprise AI Lead Enrichment | 7 | Lead enrichment |
| 16 Daily Scheduled Email (Gmail) | 2 | Small helper |
| 17 Palestine History Daily Post (Hugging Face) | 19 | Older Palestine variant |
| 18 CV Job Hunter V2 — Remote Jobs | 30 | CV/job matching |
| 19 Lead Capture and CRM Intake | 7 | Lead capture |
| 1 MRS Official — Multi-Platform | 19 | MRS multi-platform monitoring/helper |
| 20 Palestine History Daily Post (Real photos) | 18 | Older alternate Palestine version |
| 21 B2B Lead Enrichment Engine | 23 | B2B enrichment |
| 22 UK Hotel Groups Gemini + Crawl | 12 | Hotel enrichment; reconcile with prior 7-node Drive candidate |
| 23 Autonomous Outreach Intelligence | 40 | Advanced outreach automation |
| 24 MRS Cohort Group Auto-Add | 9 | Cohort/group operations |
| 25 MRS Live Student Lead Gen & Email | 25 | Student lead generation |
| 27 AI-Powered Lead Research & Personalization | 12 | Lead research and email personalization |
| 28 MRS WhatsApp Groups & Channels | 4 | WhatsApp helper; inspect credential handling before any sharing |
| 2 My Workflow 2 | 15 | Slack/CRM-style intake; identify exact parent project |
| 3 Daily Evening Digest Slack | 6 | Scheduled Slack digest |
| 4 Create Channel (Slack) Helper | 2 | Helper |
| 5 Daily Evening Digest — Error Handler | 2 | Error handler |
| 6 Building Material Store Management | 42 | Business management workflow |
| 7 My Sub-Workflow 1 (Material Store) | 2 | Building Material Store helper |
| 8 MRS Student Outreach (Gmail + …) | 22 | Student outreach |
| 9 Website Uptime Monitor | 19 | Monitoring/alerting |

Empty JSON shells/manifests: 10 AI Opportunities & Scholarship (0 nodes); 26 MRS Internship Application Integration (0 nodes).

The archive also contains a .n8n export and a .data file. These have not been published.

## Existing Drive-library shortlist versus recovered backup

The earlier eight-workflow shortlist was based on the two previously supplied Drive ZIP archives. It is not identical to recovered_workflows.zip. In particular:
- AI Lead Research & Personalized Outreach had a separate 71-node Drive export reviewed earlier; the recovered backup's 12-node AI-Powered Lead Research workflow is a distinct export/version.
- Hotel Groups Enrichment had a 7-node Drive export reviewed earlier; recovered_workflows.zip contains a 12-node UK Hotel Groups Gemini + Crawl workflow.
- CV Job Hunter V2 is present in recovered_workflows.zip as a 30-node export.
- Next Apply Native Telegram Engine is present as a 17-node export.
- Palestine and MRS Bot Hub use the exact latest exports from palestine_latest.zip.

Do not silently merge node counts or treat related exports as byte-identical. Before selecting a final public export, compare functionality, configuration, secrets, credentials, and execution evidence.

## External video and LinkedIn references

The user clarified that the eight YouTube URLs and the LinkedIn post supplied with the MRS screenshots belong to different projects, not MRS Bot Hub. Their titles/projects could not be reliably identified from the shortened URLs in the available metadata. They are kept unassigned in [external reference index](../evidence/external-references/README.md), not linked to MRS Bot Hub.

## Handling rules
- Preserve original backups; do not overwrite or delete them.
- Keep selected latest source distinct from older variants.
- Before publishing workflow JSON, remove credentials, tokens, private IDs, personal data, private URLs and environment-specific configuration.
- Static review is not runtime testing.
- A canvas screenshot or partial green node path is not proof that all branches work.
