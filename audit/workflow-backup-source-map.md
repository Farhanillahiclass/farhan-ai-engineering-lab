# n8n Backup Archive — Source Map

## Archives reviewed

Two user-supplied archives were inspected on 28 December 2026:

- recovered_workflows.zip: 31 archive entries, including 28 JSON workflow exports, one .n8n export, and one .data file.
- palestine_latest.zip: 7 entries, including 6 JSON workflow exports.

This is an inventory and source-selection note. Original archive contents were not modified.

## Source-of-truth decisions

| Workflow | Selected source | Reason |
|---|---|---|
| Palestine History Daily Post | palestine_latest.zip → New folder/Palestine History Daily Post.json | User explicitly identified this archive as containing the correct latest Palestine workflow. It has 19 nodes. |
| MRS Platform Tech — Full Bot Hub & Monitor | palestine_latest.zip → New folder/MRS Platform Tech — Full Bot Hub & Monitor (1).json | Latest supplied archive; 21 nodes. Use this for future review rather than assuming the earlier 18-node export is current. |
| RSS Lead Monitor & Telegram Bot Hub | palestine_latest.zip → New folder/RSS Lead Monitor & Telegram Bot Hub (8).json | Latest supplied archive; 86 nodes. Existing static security findings still require attention. |

## Palestine version distinction

The recovered backup contains two different Palestine workflows:

1. Palestine History Daily Post (Hugging Face) — 19 nodes, 15 connection groups.
2. Palestine History Daily Post (Real photos) — 18 nodes, 8 connection groups.

The latest archive contains Palestine History Daily Post.json with 19 nodes and 15 connection groups. Its node names and node-type counts align with the 19-node Hugging Face variant, but the JSON content is not byte-identical. Because the user explicitly designated palestine_latest.zip as the correct latest source, use that exact file as the authoritative source. Do not substitute the 18-node Real photos variant.

The latest Palestine workflow includes topic retrieval, research/caption generation, Wikipedia search, structured parsing/fallback, image generation, Telegram preview and channel delivery, Gmail delivery, a manual post-now path, and scheduled execution. This is a structural summary, not proof that all paths execute successfully.

## Other workflows in recovered backup

The backup also includes Next Apply variants, YouTube, enterprise/B2B lead enrichment, daily Gmail and Slack digests, CV Job Hunter, MRS advertising and outreach workflows, MRS cohort automation, website uptime monitoring, building-material store management, and other supporting workflows.

Do not assume every export is a separate portfolio project. Group duplicates and helper/sub-workflows by their parent project before selecting public examples.

## External video and LinkedIn references

The YouTube and LinkedIn URLs supplied with the MRS Bot Hub screenshots refer to different projects. They are not assigned to MRS Bot Hub in this repository. Their project mapping must be verified separately before linking them from workflow documentation.

## Handling rules

- Preserve original backups; do not overwrite or delete them.
- Keep the selected latest source distinct from older variants.
- Before publishing workflow JSON, remove credentials, tokens, private IDs, personal data, and environment-specific configuration.
- Static structure review is not runtime testing.
- A screenshot of a canvas or partial green node path is not proof that all branches work.
