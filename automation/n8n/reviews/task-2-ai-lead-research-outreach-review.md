# Task 2 — AI Lead Research & Personalized Outreach
## Static workflow review and release checklist

**Source reviewed:** `lead_research_outreach_workflow.json` from the supplied “Automation Workflow Library (All Projects)” ZIP archive.  
**Review type:** Static inspection of the exported JSON only. No n8n instance was connected and no workflow execution was performed.

## Overview

This is a multi-lane B2B lead research and outreach workflow. The export contains **71 nodes** and **59 connection entries** (including sticky-note documentation nodes). Its five logical lanes are:

1. **Discover leads:** scheduled/manual Apollo people search, normalization, deduplication against a Google Sheet, email enrichment, and append of new lead rows.
2. **Research and draft:** reads the services catalog and new leads, fetches company website text, asks Claude to prepare structured research and outreach drafts, then saves results and logs the draft.
3. **Approval and initial send:** reads rows marked Approved, filters to Drafted, sends an email when an email address is present and the preferred channel is not LinkedIn; otherwise it marks the lead for manual LinkedIn handling.
4. **Reply tracking:** polls Gmail, matches sender email to a lead, classifies the reply with Claude, updates the lead and logs the reply. Interested/question replies trigger an owner alert.
5. **Follow-up:** selects sent leads whose next follow-up date is due, sends the saved follow-up draft, and updates the follow-up count/date.

## Strengths visible in the export

- The workflow separates discovery, research, approval, reply tracking, and follow-up into understandable lanes.
- Initial outreach has a human approval gate: the send lane reads rows with `Approval = Approved` and then checks that the status is `Drafted`.
- The Claude drafting instruction tells the model to use only supplied prospect and website facts, avoid invented metrics or relationships, keep the email short, and include an opt-out sentence.
- LinkedIn is treated as a manual queue rather than an automated send action.
- Reply classification includes an Unsubscribe category; the update logic maps it to `Do Not Contact` and clears the next follow-up date.
- Follow-up selection has a configured maximum count and requires a due date and a non-empty draft.
- The workflow writes separate outreach log entries for draft, initial send, reply, and follow-up events.

## Important findings and release blockers

### 1. The approval gate does not cover automatic follow-ups
The initial email lane checks the Approval column. The follow-up lane reads rows whose Status is `Sent` and selects due follow-ups; it does not check a separate approval value before sending. This means the human approval step visible in Lane C should not be described as approval of every later message.

**Required change:** Add an explicit, auditable follow-up permission/approval condition before the follow-up Gmail node. Ensure the condition is rechecked immediately before sending.

### 2. Unsubscribe and send operations need stronger race protection
The reply lane maps an unsubscribe classification to `Do Not Contact`, and the follow-up lane's read filter is Status = `Sent`, so a row already updated to `Do Not Contact` should not be selected by a later read. However, a follow-up run may already have read a row before an unsubscribe update arrives. The export does not show an atomic suppression lock or a final status re-check immediately before Gmail send.

**Required change:** Maintain a durable suppression/Do-Not-Contact flag and perform a final re-check before every send. Make concurrent send/reply processing safe and idempotent. Do not rely on the AI classifier alone for compliance-sensitive suppression; provide a manual review path for uncertain replies.

### 3. Follow-up timing logic needs correction and testing
The follow-up selector uses the current date and the configured maximum count. The scheduling code computes the next gap from the configured day array, but the logic should be verified for all supported configurations and date/time-zone boundaries. It uses UTC ISO date strings, which may differ from the operator's local business date.

**Required change:** Define whether follow-up offsets are measured from the initial send or from the previous follow-up; implement that rule explicitly. Use a configured business timezone and test day-boundary cases, missing dates, malformed values, and maximum-follow-up behavior.

### 4. Website fetching needs SSRF and content-safety controls
The company website HTTP Request node accepts a URL derived from a lead's Company Website field. The prompt then includes scraped website text. A public lead record is untrusted input; the URL must not be allowed to reach private, loopback, link-local, or internal network destinations. Website content must also be treated as untrusted prompt input, not as instructions.

**Required change:** Validate and normalize URLs, allow only approved public HTTP(S) destinations, block private/internal IP ranges and unsafe redirects, set response-size/time limits, and clearly delimit website text as untrusted reference material in the model prompt.

### 5. Reply classification uses limited email content
The reply prompt uses the Gmail snippet/text field rather than demonstrating a complete, robust extraction of the reply body and thread context. Snippets can be incomplete and may omit the actual request to unsubscribe or other important context.

**Required change:** Extract the relevant plain-text reply body safely, remove quoted history/signatures where practical, retain enough context for classification, and route ambiguous or low-confidence classifications to a human. Confirm that unsubscribe requests are suppressed even when the classifier output is uncertain.

### 6. Configuration is duplicated across lanes
The same placeholder configuration block appears in multiple lanes. This creates a risk that the sheet ID, owner address, sender identity, company details, audience criteria, or follow-up policy will be changed in one lane but not the others.

**Required change:** Centralize shared configuration or add a preflight check that confirms every lane uses identical approved values. Replace placeholders only in a private deployment copy; never commit real personal addresses, sheet IDs, or credentials.

### 7. Lead scoring and data quality need guardrails
The draft-preparation code converts the model's fit score to a number and compares it with the configured minimum. The visible logic does not clamp or reject out-of-range values, nor does it verify that matched service names exist exactly in the catalog.

**Required change:** Validate the model output against a strict schema and business rules (score range, allowed channel, exact catalog service names, required email fields). Route invalid or incomplete output to review rather than allowing it to proceed.

### 8. Duplicate prevention is not fully race-safe
The discovery lane checks existing lead identifiers and uses email, LinkedIn URL, and name/company combinations for deduplication. This is useful within a run, but the export does not establish an atomic uniqueness constraint across simultaneous runs.

**Required change:** Use a persistent unique key or serialized processing/locking strategy and test overlapping scheduled/manual runs.

### 9. Privacy and data-retention policy are not defined in the export
The workflow stores names, job titles, company details, contact information, research, generated drafts, reply summaries, and outreach logs in Google Sheets.

**Required change:** Document the lawful source and permitted use of contact data, restrict sheet access, minimize stored data, define retention/deletion periods, and provide a process for access, correction, and suppression requests. Use only contacts and channels permitted by the applicable rules and platform terms.

## Portfolio publication recommendation

**Recommendation: keep this as a strong portfolio candidate, but do not publish the raw export yet.** The architecture demonstrates useful integration of Apollo, Google Sheets, Claude, Gmail, scheduled triggers, human approval, and reply/follow-up state tracking. The security, privacy, suppression, and follow-up controls above should be addressed before presenting it as a deployable workflow.

For the public portfolio, publish:
- this static architecture/review document;
- a sanitized architecture diagram or node/lane overview;
- a sanitized export only after all IDs, addresses, credentials, account references, and private data are removed and the workflow is reviewed in a test environment;
- execution evidence only after controlled tests are actually run.

Do not describe this workflow as tested, working, production-ready, or compliant based on this static review. No workflow activation, execution, credential use, or source-file modification was performed during this review.

## Suggested test plan before release

- Import into a clean, isolated n8n test workspace and resolve all required node/package versions.
- Configure test-only Apollo, Anthropic, Google Sheets, and Gmail credentials.
- Verify discovery with empty, duplicate, and partially populated lead records.
- Verify invalid model output and scores outside the allowed range are stopped.
- Verify an unapproved lead never reaches the initial Gmail send node.
- Verify LinkedIn-only leads remain in the manual queue.
- Verify unsubscribe, not-interested, out-of-office, unknown sender, and ambiguous reply paths.
- Verify no follow-up is sent after suppression, including when reply and follow-up runs overlap.
- Verify follow-up count, dates, timezone handling, and maximum-follow-up behavior.
- Verify website URL restrictions, redirects, response limits, and prompt-injection-resistant handling of fetched content.
- Verify logs do not expose credentials or unnecessary personal information.
