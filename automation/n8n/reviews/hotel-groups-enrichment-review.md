# Hotel Groups Enrichment — Static Workflow Review

## Source reviewed
- Export: `hotel_groups_enrichment_workflow.json`
- Source archive: `Automation Workflow Library (All Projects)`
- Nodes: **7**
- Review type: static JSON inspection only; no n8n import or execution performed.

## Purpose and flow
A manual trigger reads hotel-group rows from Google Sheets. A Code node expands each group into three target roles (Owner/MD, Finance Director and Head of Engineering). The workflow queries Apollo People Search, selects a likely organization/person match, validates returned phone strings against a UK `+447` mobile pattern, merges results per group and writes the enriched data back to Google Sheets.

## Positive design points
- Clear seven-node flow with a manual start.
- Expands a consistent role list for each group.
- Leaves fields blank when no confident person match is found rather than inventing a contact.
- Records comments when a phone or email is unavailable.
- Groups role-level results into one row per hotel group.

## Risks and required improvements
1. **Organization matching:** matching uses normalized organization-name substring comparisons. This can produce false positives, especially for short or similar names. Require stronger matching and human review.
2. **Phone validation:** matching the `+447` pattern checks formatting only; it does not prove the number is active, belongs to the person or is authorized for outreach.
3. **Personal data:** names, direct phone numbers, emails and LinkedIn URLs are personal data. Establish a lawful basis, access controls, retention/deletion rules and a clear purpose before collection or use.
4. **Apollo usage:** confirm API access, field permissions, rate limits and applicable provider terms. Do not bypass unavailable/unlocked fields.
5. **Google Sheets safety:** use a test sheet first, confirm the target document/tab and row mapping, and prevent overwriting unrelated columns.
6. **Data minimization:** collect only fields required for the stated business purpose; avoid retaining unnecessary direct contact details.
7. **Duplicate and stale data:** add a stable group/person key, update timestamps and a revalidation policy.
8. **Credentials:** use n8n Credentials for Apollo and Google Sheets; remove spreadsheet identifiers and account-specific settings from public exports.

## Portfolio decision
**Useful portfolio candidate after privacy and matching improvements.** It demonstrates role expansion, API enrichment, heuristic matching, validation, aggregation and Sheets write-back. Keep it behind the larger AI/automation examples in portfolio priority.

## Verification boundary
Static inspection only. No Apollo request, Google Sheets write-back, phone verification or runtime test was performed.
