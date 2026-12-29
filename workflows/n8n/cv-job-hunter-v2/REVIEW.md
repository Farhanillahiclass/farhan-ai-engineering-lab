# CV Job Hunter V2 — Static Workflow Review

**Source reviewed:** `cv-job-hunter-v2.json` from the supplied “Automation Workflow Library (All Projects)” ZIP archive.  
**Review type:** Static inspection of the exported JSON only. No n8n instance was connected and no workflow execution was performed.

## Overview

The export contains **30 nodes** and **22 connection entries**. It is a CV-based remote-job discovery and matching workflow with three main stages:

1. **CV intake and profile creation:** a form accepts one PDF CV, extracts its text, and sends it to Claude to produce a structured profile (target roles, search keywords, skills, level, and summary).
2. **Job discovery and matching:** scheduled runs fetch listings from Remotive (software and data categories) and RemoteOK, remove duplicates and apply heuristic filters, then ask Claude to score each remaining listing and write a short cover note.
3. **Tracking and digest:** accepted matches are appended to a Google Sheets Jobs tab and a digest is sent through Telegram and Gmail. The digest explicitly says the workflow has not applied to the jobs.

## Strengths visible in the export

- The workflow separates CV intake, job discovery, matching, tracking, and notification.
- The form accepts PDF files only and requires a file upload.
- The CV-analysis prompt instructs the model not to include phone numbers, email addresses, or addresses in its output.
- The job sources are explicitly represented by separate Remotive and RemoteOK HTTP Request nodes.
- Existing job links are read from the tracker and checked to reduce repeat entries.
- A first-pass filter checks for suspicious phrases, seniority terms, location restrictions, and broad role relevance.
- Claude scoring uses a structured output with a numeric score, a legitimacy flag, a reason, and a cover note.
- The final digest says that jobs are **not applied to automatically**; the user must open the listing and apply separately.

## Important findings and release blockers

### 1. The export contains private configuration values
The Settings node includes a Google Sheets document ID, a notification email address, and a Telegram chat identifier. These are account-specific configuration values and should not be published in a public raw export.

**Required change:** Replace them with neutral placeholders in a release copy. Keep real values in n8n credentials or private environment variables. Review the complete export and execution data for any other personal or account-specific values before publication.

### 2. “Your CV is never saved” is too broad
The form's confirmation text and sticky-note documentation say the CV is not saved. The workflow does extract the uploaded CV and sends its text to the AI analysis node. It also saves a derived profile (roles, keywords, skills, level, and summary) in Google Sheets. The export alone does not establish whether n8n execution history, binary data, logs, or the external AI provider retain submitted content.

**Required change:** Replace the absolute claim with a precise, verified data-handling statement. Configure and test n8n execution-data retention and binary-data handling, review provider data settings, and document exactly what is stored, where, and for how long.

### 3. Public CV upload needs privacy and abuse controls
The form is an intake point for sensitive personal information. The visible form configuration does not itself demonstrate authentication, upload-rate limits, malware scanning, file-size limits, or a user-facing privacy/consent notice.

**Required change:** Add appropriate access controls, upload-size and type validation, malware scanning, rate limits, a privacy notice, consent, and a clear deletion process. Do not expose the form publicly until these controls are configured and tested.

### 4. Job filtering cannot guarantee that a listing is genuine
The code uses phrase and email-pattern checks to remove suspicious listings, while Claude returns a `looks_legit` boolean. These are useful screening signals, not verification that an employer or vacancy is genuine. A scam can avoid the listed phrases, and a legitimate listing can be incorrectly filtered.

**Required change:** Describe this feature as heuristic scam screening, not a definitive scam detector. Keep the original source link, show the reason for flags, and require the user to verify the employer and listing on the employer's official website before sharing information or applying.

### 5. Location filtering may reject eligible opportunities
The code uses broad substring lists for blocked regions and a small set of worldwide terms. Location text can be ambiguous, and a listing marked “Remote” may still have country-specific eligibility conditions. The Claude prompt separately asks the model to consider whether a role is open to Pakistan, but that depends on the listing description supplied.

**Required change:** Treat country eligibility as unverified unless the listing explicitly states it. Preserve the original location text, add a distinct eligibility status (Confirmed / Unclear / Not eligible), and route unclear cases to manual checking rather than silently treating the AI score as proof.

### 6. Match scores are model estimates, not probabilities
The score is a model-generated 0–100 fit score. The export does not show a calibrated scoring method or evidence that a score corresponds to a probability of getting an interview or job.

**Required change:** Label it “AI match score” and explain the criteria. Validate the score range and required output fields, and avoid language implying a guaranteed match or hiring outcome.

### 7. Job descriptions are untrusted external input
Job descriptions from external APIs are passed into an AI scoring prompt. The export does not show explicit handling for prompt-injection text embedded in listings.

**Required change:** Clearly delimit listing text as untrusted data and instruct the model to ignore instructions contained inside it. Keep model output constrained to the schema and never let listing text control workflow actions or credentials.

### 8. Duplicate handling and concurrent runs need testing
The workflow reads existing job links and uses a set to avoid duplicates during filtering. The tracker append operation is not shown as an atomic uniqueness check. Overlapping scheduled/manual executions could still append the same listing more than once.

**Required change:** Add a persistent unique key or serialized/atomic upsert strategy and test overlapping runs, changed URLs, and duplicate records from both sources.

### 9. Output escaping and URL validation should be strengthened
The digest builder escapes HTML text characters before embedding listing fields. However, escaping text does not validate that a link is a safe destination. The code checks that a link begins with `https://`, but it does not demonstrate a domain allowlist or a complete URL validation policy.

**Required change:** Parse and validate URLs, permit only expected public schemes, reject malformed or deceptive destinations, and display the destination domain clearly. Keep link validation separate from HTML escaping.

### 10. Credentials and external service setup are not demonstrated
The export references Google Sheets, Telegram, Gmail, and Anthropic credentials. A static export cannot confirm that credentials are connected, authorized, correctly scoped, or operational.

**Required change:** Reconnect services in a test workspace using least-privilege credentials and test each integration without using personal production data.

## Portfolio publication recommendation

**Recommendation: retain CV Job Hunter V2 as a portfolio candidate, but do not publish the raw export.** It demonstrates a clear workflow combining PDF intake, text extraction, AI profile generation, public job feeds, heuristic filtering, AI matching, spreadsheet tracking, and notifications.

Before publication:
- remove the account-specific values from the Settings node;
- revise the “CV is never saved” claim to match verified retention behavior;
- add privacy and upload controls;
- describe legitimacy checks and match scores as estimates, not guarantees;
- validate listing URLs and test duplicate/concurrent-run behavior;
- publish a sanitized export only after a controlled import and test.

Do not describe this workflow as tested, working, production-ready, or as guaranteeing genuine jobs. No workflow activation, execution, credential use, or source-file modification was performed during this review.

## Suggested test plan before release

- Import into an isolated n8n test workspace and resolve required node/package versions.
- Use synthetic CVs only; verify that the output excludes direct contact details.
- Verify what is stored in Google Sheets, n8n execution history, logs, and external AI requests.
- Test invalid, oversized, malformed, and repeated PDF submissions.
- Test empty profile fields and invalid model output.
- Test duplicate jobs from both sources and overlapping scheduled/manual runs.
- Test listings with worldwide, country-specific, ambiguous, and missing eligibility information.
- Test scam-like and legitimate sample descriptions, including misleading or prompt-injection text.
- Verify score boundaries and ensure low-quality or invalid results are routed safely.
- Verify notification delivery with test accounts and confirm no automatic application is performed.
- Verify all outbound links and ensure logs contain no CV text, credentials, or unnecessary personal information.
