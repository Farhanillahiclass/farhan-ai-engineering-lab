# MRS Platform Tech — Full Bot Hub & Monitor — Static Workflow Review

## Authoritative source
- Archive: `palestine_latest.zip`
- Export: `New folder/MRS Platform Tech — Full Bot Hub & Monitor (1).json`
- Nodes: **21** (19 functional nodes + 2 sticky notes)
- Export metadata: `active: false`
- Review type: static JSON inspection; no import or execution performed as part of this archive review.

The earlier 18-node review is superseded. Use this 21-node export as the current source of truth.

## Purpose and flow

### Scheduled monitoring lane
1. Every Hour Trigger starts the monitoring cycle.
2. Fetch MRS Platform Site and Fetch MRS LMS & Internships retrieve two sources.
3. Merge MRS Sources combines the results.
4. Extract & Score MRS Lead applies the workflow's code-based extraction/scoring logic.
5. Has MRS Leads? checks whether there are leads.
6. Save MRS Lead to Tracker writes records to an n8n Data Table.
7. Send MRS Alert sends a Telegram notification.

### Interactive Telegram bot lane
1. Telegram Bot Trigger receives Telegram updates.
2. Ack Callback Query acknowledges callback interactions.
3. Is Callback Query? separates callback events from other messages.
4. Route Button Action handles button choices.
5. Update Confirmed Lead and Send Confirm Message handle lead confirmation.
6. Fetch Live MRS Page and Send Live Snapshot provide a live page snapshot.
7. Build MRS Bot Hub Reply and Send MRS Hub Reply produce the general bot response.

The latest export also includes a Gemini Lead Analyst node and two explanatory sticky notes. The static export shows the AI node in the workflow, but the presence of a node alone does not establish that every runtime path invokes it.

## Positive design points
- Combines scheduled monitoring with an interactive Telegram bot.
- Separates the monitoring lane from callback/menu handling.
- Uses Data Tables for lead tracking and confirmation state.
- Explicitly acknowledges callback queries.
- Provides confirmation, live snapshot and general reply routes.

## Risks and required improvements
1. **Scoring quality:** describe scores as a heuristic unless the code and evaluation data support stronger claims.
2. **Duplicate prevention:** define stable source-item identifiers or content hashes and verify behavior across repeated hourly runs.
3. **Lead semantics:** ensure placeholder contact fields are never treated as real contact details or used for outreach.
4. **Data Table integrity:** configure schema, unique keys, retention and concurrent-write behavior.
5. **Telegram access control:** restrict bot use to authorized user/chat IDs; validate callback data and record identifiers.
6. **Website fetching:** configure timeouts, response-size limits, retries, backoff and parsing fallbacks.
7. **Privacy:** minimize stored chat and lead data and document retention/deletion.
8. **Credentials:** configure Telegram and external service credentials through n8n Credentials; keep IDs and secrets out of public exports.
9. **Error handling:** verify explicit handling for failed HTTP requests, Data Table operations, Gemini calls and Telegram API calls.
10. **Gemini node:** verify whether it is connected to the intended execution path and document exactly what it analyzes.

## Version decision
Use the **21-node export from palestine_latest.zip**. The previously reviewed 18-node export is historical only and must not replace this current source.

## Portfolio decision
Good portfolio candidate after security, data-integrity and runtime validation. Do not publish the raw export until credentials, destination identifiers and environment-specific configuration are sanitized.

## Verification boundary
The archive metadata says `active: false`; this does not describe the current state of a separately deployed n8n workflow. The user's screenshots show a published workflow canvas and green indicators on part of a callback route, but do not establish complete branch coverage or successful hourly monitoring.


## Screenshot evidence

The following user-supplied screenshots are archived in the portfolio:
- [Workflow overview](../../../evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-workflow-overview-001.webp)
- [Callback route view](../../../evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-callback-execution-002.webp)
- [Telegram bot response](../../../evidence/screenshots/n8n/mrs-platform-tech-bot-hub/mrs-platform-tech-bot-hub-telegram-response-003.webp)

The screenshots support the visible workflow structure, part of the callback route and an example Telegram response. They do not prove that every route or the hourly monitoring lane executed successfully.
