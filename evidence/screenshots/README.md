# Portfolio Screenshot Evidence

This folder is the central intake and archive location for screenshots that support the portfolio projects and workflow reviews.

## How to submit screenshots

1. Upload new screenshots into this folder (or attach them in the ChatGPT conversation).
2. Tell ChatGPT which workflow or project the screenshot belongs to, if known.
3. ChatGPT will inspect the image, identify what it proves, suggest a clear filename, and place it in the correct project/workflow subfolder when the image file is available for repository upload.
4. Keep the original screenshot until the renamed and organized copy has been verified.

## Folder structure

Screenshots are organized by project or workflow, for example:

```text
evidence/
└── screenshots/
    ├── README.md
    ├── n8n/
    │   ├── rss-lead-monitor-v6/
    │   ├── task-2-ai-lead-research/
    │   ├── cv-job-hunter-v2/
    │   ├── palestine-history-daily-post/
    │   ├── next-apply-native-telegram/
    │   ├── mrs-platform-tech-bot-hub/
    │   ├── daily-evening-digest-slack/
    │   └── hotel-groups-enrichment/
    └── other-projects/
```

Subfolders will be created when the first approved image for that category is ready. Empty folders are not tracked by Git.

## Filename convention

Use descriptive, lowercase, hyphen-separated names:

`YYYY-MM-DD-workflow-stage-result-##.png`

Examples:

- `2026-12-28-rss-v6-execution-001-succeeded.png`
- `2026-12-28-rss-v6-telegram-callback-confirmed-001.png`
- `2026-12-28-rss-v6-webhook-auth-rejected-001.png`

Use `.jpg` or `.webp` when that matches the original image format. Do not change an image extension unless the file is actually converted.

## Evidence handling rules

- Preserve the original image content; do not fabricate, edit, or alter execution results.
- Crop or redact only when necessary to remove private information, and keep the unmodified original private.
- Never publish API keys, access tokens, passwords, webhook URLs containing secrets, personal email addresses, private chat IDs, customer data, or confidential business information.
- Prefer screenshots that clearly show the workflow name, relevant node/action, execution status, and timestamp.
- Record what the screenshot proves and what it does not prove. A successful execution does not automatically prove every branch or security control works.
- Do not include screenshots that expose credentials or private information before they are safely redacted.

## Evidence index

For each uploaded screenshot, the related project or workflow documentation should link to the evidence file and briefly state:

- what was tested;
- observed result;
- date/time, where visible;
- any untested branches or limitations.

Screenshots are supporting evidence, not a substitute for source review or repeatable tests.


## Workflow evidence indexes

- [MRS Platform Tech — Full Bot Hub & Monitor](./n8n/mrs-platform-tech-bot-hub/README.md) — screenshot descriptions, proposed filenames, and supplied video/social references. The image binaries are not yet stored in GitHub.
