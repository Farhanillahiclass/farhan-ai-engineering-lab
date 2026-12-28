# MRS Platform Tech — Full Bot Hub & Monitor — Static Workflow Review

## Source reviewed
- Export: `MRS Platform Tech - Full Bot Hub & Monitor.json`
- Source archive: `Automation Workflow Library (All Projects)`
- Nodes: **18**
- Export snapshot: `active: true`
- Review type: static JSON inspection only; no n8n import or execution performed.

## Purpose and flow
The workflow checks the MRS Platform website and LMS/internship sources on an hourly schedule, merges the fetched data, extracts/scorers items, stores lead records in an n8n Data Table and sends Telegram alerts.

A separate Telegram bot path receives updates, acknowledges callback queries, routes button actions, updates a confirmed lead record, sends confirmation messages, fetches a live MRS page snapshot and builds a bot response.

## Positive design points
- Combines scheduled monitoring with an interactive Telegram bot.
- Uses a Data Table to retain lead/tracking information.
- Includes callback acknowledgement and conditional/switch routing for button actions.
- Separates lead alerting from interactive bot handling.
- The selected 18-node Bot Hub version is more complete than the overlapping 12-node Monitor & Alert Copy.

## Risks and required improvements
1. **Scoring quality:** the visible scoring code assigns fixed values based on whether the item is a live snapshot. It is not a learned or evidence-based lead score. Document it as a simple priority heuristic.
2. **Duplicate prevention:** the visible post key is based on a fixed target URL and title, so different page changes may collapse into the same key. Define a stable content hash or source-item identifier and test update behaviour.
3. **Lead semantics:** the code sets a placeholder-style lead email value. Do not treat it as a real contact address or send outreach to it.
4. **Data Table configuration:** configure the correct table, schema, uniqueness rules and retention. Test concurrent executions and repeated hourly runs.
5. **Telegram security:** restrict bot access to authorized user/chat IDs; validate callback data and ensure callback actions cannot update arbitrary records.
6. **Website fetching:** set timeouts, response-size limits, retry/backoff and parsing fallbacks. Avoid assuming every response is valid HTML.
7. **Privacy:** store only the minimum information needed and define retention/deletion rules for lead records and chat identifiers.
8. **Credentials:** configure Telegram credentials and all destination/table settings through n8n Credentials or environment variables.
9. **Monitoring:** add explicit error handling and a safe alert path for failed fetches, Data Table writes and Telegram API calls.

## Version decision
Prefer **Full Bot Hub & Monitor (18 nodes)** over the overlapping **Monitor & Alert Copy (12 nodes)**. Keep the shorter export only as a historical fallback, not as a separate portfolio project.

## Portfolio decision
**Good portfolio candidate after security and data-integrity fixes.** It demonstrates scheduled monitoring, parsing, simple prioritization, persistent tracking and Telegram callback interactions. Sanitize configuration and test in a non-production environment before publishing the JSON.

## Verification boundary
The export snapshot's `active: true` value does not prove current runtime status. This review is based on the JSON structure and visible code only.
