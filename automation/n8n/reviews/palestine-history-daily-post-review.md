# Palestine History Daily Post — Static Workflow Review

## Source reviewed
- Export: `Palestine-History-Workflow_2026-11-15.json`
- Source archive: `Automation Workflow Library (All Projects)`
- Nodes: **54**
- Export snapshot: `active: false`
- Review type: static JSON inspection only; no n8n import or execution performed.

## Purpose and flow
This workflow researches a selected historical topic, drafts a post, runs a fact-checking stage, prepares a caption and image assets, and sends preview/publishing messages through Telegram and email. It includes a daily scheduled trigger and a manual trigger.

The export contains parallel/alternative research and generation paths using agent/model nodes, Cloudflare API requests, Wikipedia, Semantic Scholar, Wikimedia Commons, Tavily and Firecrawl. It also builds a research dossier PDF and can save the report to Google Drive.

The publishing path includes Telegram image/caption delivery to a channel. The Instagram-labelled Telegram button/email content is a manual handoff; this export does not establish direct Instagram publishing.

## Positive design points
- Separates research, writing and fact-checking stages.
- Uses structured output parsers for several model stages.
- Includes a source-evidence gate: the `Check Verified Notes` code requires at least three sourced notes and at least one note with two or more sources before continuing.
- Uses Wikimedia Commons metadata to construct image credit information.
- Provides a personal preview/report path before channel publication.
- Includes failure-notification and wait nodes.

## Risks and required improvements
1. **Human editorial approval:** the evidence gate is a count-based check, not proof that sources genuinely support each claim. Add a mandatory human approval step before any public channel post.
2. **Historical accuracy:** distinguish established facts, interpretation and disputed claims. Require source URLs and dates for each factual claim; do not let an AI-generated summary become its own evidence.
3. **Source quality:** Wikipedia and search results can help discovery, but important claims should be checked against primary sources and reputable scholarship.
4. **Image rights:** retain the exact Commons file page, creator, license and attribution requirements. Do not treat a generic “free license” fallback as sufficient licensing evidence.
5. **Sensitive content:** apply a neutral, respectful editorial policy and avoid inflammatory or unsupported claims.
6. **Publishing controls:** separate preview from publish, restrict destination channel IDs, and prevent accidental duplicate posts.
7. **Credentials and destinations:** remap Telegram, Gmail, Cloudflare, Firecrawl/Tavily and Google Drive credentials using n8n Credentials or environment variables. Keep IDs and secrets out of public exports.
8. **Reliability:** add retry/backoff and explicit handling for missing research, invalid model JSON, unavailable image results and PDF-generation failures.

## Portfolio decision
**Strong candidate for a reviewed portfolio case study after hardening.** It demonstrates multi-stage research, structured AI outputs, evidence checks, document generation and messaging integration. Do not publish the raw export until credentials, destination identifiers and configuration are sanitized and the workflow is imported and tested in a safe environment.

## Verification boundary
This review describes the exported structure and visible code only. It does not prove factual correctness, successful execution, current API compatibility, or production readiness.
