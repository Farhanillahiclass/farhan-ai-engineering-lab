# Next Apply — Native Telegram Engine — Static Workflow Review

## Source reviewed
- Export: `Next Apply - Native Telegram Engine.json`
- Source archive: `n8n-20261228T064255Z-1-001.zip`
- Nodes: **17**
- Export snapshot: `active: true`
- Review type: static JSON inspection only; no n8n import or execution performed.

## Purpose and flow
The workflow gathers items from six RSS feeds (scholarship/opportunity sources, remote-work listings and Google News searches) plus the RemoteOK jobs API. It merges the results, formats and scores items, loops through posts, sends Telegram messages, waits between sends and sends a batch summary.

## Visible scoring and formatting logic
The code starts each item at **75** and adds **4** for each matching keyword from a fixed AI/ML, Python, data-science, scholarship, internship and remote-work keyword list, capped at **99**. This is a simple keyword score, not a probability, verified match score or assessment of eligibility.

## Positive design points
- Multiple feeds provide a broader discovery pool.
- Includes both scheduled and manual triggers.
- Has a merge, formatting/deduplication stage and batched Telegram delivery.
- Includes a wait node intended to reduce message bursts.
- Sends a batch summary after processing.

## Risks and required improvements
1. **Remove misleading verification language:** the batch summary calls posted items “verified opportunities”, but the visible workflow does not establish employer, provider, deadline or application-link verification. Use wording such as “collected opportunities”.
2. **Score transparency:** label the number as a keyword relevance score; show the matched terms and avoid presenting it as a percentage probability.
3. **Source validation:** check canonical URLs, redirects, expired deadlines, duplicate listings and source reputation before posting.
4. **Eligibility:** do not imply that a user qualifies for an opportunity based only on keyword matches. Preserve eligibility details from the original listing.
5. **Content safety:** sanitize feed content before inserting it into Telegram Markdown; handle malformed markup and unusually long descriptions.
6. **Rate limits and failures:** add explicit Telegram API error handling, retry/backoff and a record of failed messages. Confirm that the loop and summary count reflect successful sends rather than attempted sends.
7. **Deduplication persistence:** inspect whether the current dedupe is limited to the current execution. Add persistent keys and a retention policy if duplicates across scheduled runs must be prevented.
8. **Configuration:** move Telegram chat IDs and any API credentials into n8n Credentials or environment variables.

## Version decision
Keep the **Native Telegram Engine** as the preferred version over the WhatsApp variant. The WhatsApp export contains a credential-like GreenAPI token embedded in a URL and should not be published. If that value was real, revoke/rotate it before further use.

## Portfolio decision
**Good portfolio candidate after content and delivery hardening.** It shows RSS/API aggregation, data normalization, heuristic scoring, deduplication, batching and Telegram delivery. Do not publish the raw JSON until configuration is sanitized and runtime tests are completed.

## Verification boundary
The export snapshot's `active: true` value is not proof that the workflow is currently active or working. This is a static review, not a successful execution test.
