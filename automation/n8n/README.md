# Selected n8n Automation Workflows

This directory contains the portfolio shortlist selected from the two workflow-library ZIP archives reviewed on 2026-12-28.

The workflow exports are **not published yet**. Each candidate must pass the privacy, credential, security, import, and execution checks listed below before its sanitized export is added.

## Selected candidates

| # | Workflow | Portfolio decision | Current status |
|---|---|---|---|
| 1 | RSS Lead Monitor & Telegram Bot Hub — V6 | Primary RSS lead-monitoring project; keep V3 as historical fallback only | Security fixes required |
| 2 | AI Lead Research & Personalized Outreach | Advanced multi-stage research, human approval, email, and follow-up workflow | Configure and test |
| 3 | CV Job Hunter V2 | CV intake, job aggregation, filtering, AI scoring, tracking, and notifications | Remove personal configuration data |
| 4 | Palestine History Daily Post | Research, writing, fact-checking, and publishing-assistance pipeline | Configure credentials; human review required |
| 5 | Next Apply — Native Telegram Engine | Primary Next Apply version; do not publish the exposed-token WhatsApp variant | Improve scoring and wording |
| 6 | MRS Platform Tech — Full Bot Hub & Monitor | Primary MRS bot-hub version; prefer over the overlapping 12-node alert copy | Configure credentials and validate |
| 7 | Daily Evening Digest Slack | Compact scheduled jobs and AI-news digest | Configure credentials and test |
| 8 | Hotel Groups Enrichment | Specialist role/contact enrichment workflow | Remove client-specific references and configure |


## Individual static reviews

- [RSS Lead Monitor V6 hardening guide](security/rss-lead-monitor-v6-hardening.md)
- [AI Lead Research & Personalized Outreach](reviews/task-2-ai-lead-research-outreach-review.md)
- [CV Job Hunter V2](reviews/cv-job-hunter-v2-review.md)
- [Palestine History Daily Post](reviews/palestine-history-daily-post-review.md)
- [Next Apply — Native Telegram Engine](reviews/next-apply-native-telegram-review.md)
- [MRS Platform Tech — Full Bot Hub & Monitor](reviews/mrs-platform-tech-bot-hub-review.md)
- [Daily Evening Digest Slack](reviews/daily-evening-digest-slack-review.md)
- [Hotel Groups Enrichment](reviews/hotel-groups-enrichment-review.md)

## Required release checks

- Replace credentials with n8n credential references or documented environment variables.
- Remove tokens, personal identifiers, private chat IDs, client sheet IDs, private URLs, and sample customer data.
- Fix the RSS V6 webhook guard so a missing token fails closed.
- Restrict RSS V6 outbound callback URLs to a strict allow-list and enforce idempotency.
- Import each workflow into a separate test workspace and map credentials.
- Run safe test data and record execution evidence.
- Document external services, required credentials, setup steps, limitations, and screenshots.
- Do not describe a workflow as tested or production-ready without successful execution evidence.

## Important review notes

- The shortlist is based on static inspection of supplied ZIP archives, not live Google Drive access.
- Complete JSON structure and node connections were checked, but runtime behavior was not proven.
- Some other JSON files in the archives were manifests or empty shells, not importable n8n exports.
- The WhatsApp Next Apply variant is excluded because its export contained a credential-like token in its request URL. Rotate that token if it is genuine.
- The CV Job Hunter export contained personal configuration values and must be sanitized before sharing.
- The Palestine workflow's Instagram step is a manual handoff, not direct Instagram auto-publishing.

See [the detailed Drive workflow library review](../../audit/drive-workflow-library-review.md) for the full findings and version decisions.
