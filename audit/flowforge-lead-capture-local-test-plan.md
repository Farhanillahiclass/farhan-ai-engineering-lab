# Lead Capture & CRM — Local Test Plan and Source Review

**Source:** `workflows/01-lead-capture-crm/` in FlowForge-AI  
**Purpose:** Safe first workflow for local n8n validation before any Cloud comparison.  
**Execution status:** Not imported or executed by this review.

## 1. Source review findings

### Workflow structure

The export contains:
- A standalone POST Webhook using Header Auth.
- Input normalization and required-field checks for request ID, name, and email.
- A Google Sheets read-before-write duplicate check by request ID or email.
- A Google Sheets append action for a new lead.
- A Gmail notification action.
- A separate Execute Workflow Trigger path for parent-workflow calls.

The workflow export is inactive and contains configuration placeholders for the spreadsheet ID and sales recipient. No provider credential is included in the export.

### Known limitations

1. **Read-before-write race:** Two simultaneous requests can both pass the duplicate lookup before either appends a row. This is not strict exactly-once processing.
2. **Partial side effect:** The row is appended before Gmail sends. If Gmail fails, the lead may exist without a notification. The README correctly calls out the need for durable notification state and recovery.
3. **HTTP status code needs verification:** The validation-error Code node returns an `httpStatus: 422` field, but the Webhook is configured with `responseMode: lastNode`. A field in the JSON output does not by itself guarantee the actual HTTP response status is 422. Verify the response in a local test; if necessary, use an explicit Respond to Webhook configuration.
4. **Credential setup remains required:** Header Auth is selected as the Webhook authentication mode, but an actual Header Auth credential must be assigned in n8n. Google Sheets and Gmail credentials also need to be configured.
5. **Duplicate key policy:** The n8n duplicate check blocks matching request IDs or email addresses. Confirm whether the intended business rule is one record per email address, even if a person submits a later legitimate enquiry.

## 2. Safe local test setup

1. Use a separate local n8n test workspace/project.
2. Import only `workflows/01-lead-capture-crm/workflow.json`.
3. Keep the workflow inactive while inspecting nodes and configuring the test copy.
4. Use a newly created test Google Sheet with a `Leads` tab and the documented columns.
5. Use a test email account or a controlled test inbox. Do not use customer addresses.
6. Create a Header Auth credential in n8n and assign it to the Webhook node.
7. Set the spreadsheet ID and test recipient in the imported test copy only.
8. Do not import the parent dispatcher or Apps Script adapter for this first isolated test.

## 3. Acceptance test cases

Use synthetic data only.

| ID | Test | Expected result |
|---|---|---|
| LC-01 | Valid request with unique request ID and email | One row is appended; notification action executes; success result returned |
| LC-02 | Missing name | Validation rejection; no row and no email |
| LC-03 | Missing request ID | Validation rejection; no row and no email |
| LC-04 | Invalid email format | Validation rejection; no row and no email |
| LC-05 | Repeat same request ID | Duplicate result; no second row or email |
| LC-06 | New request ID but same email | Duplicate result; no second row or email |
| LC-07 | Missing/invalid Header Auth | Request is rejected before business processing |
| LC-08 | Google Sheets credential unavailable | Visible failed execution; no false success |
| LC-09 | Gmail credential unavailable after append | Confirm row exists and execution fails; document recovery behavior |
| LC-10 | Inspect invalid request HTTP response | Confirm whether actual HTTP status matches intended 422 |

## 4. Evidence record

For each case record:
- Test ID and date.
- Local n8n version.
- Execution result (success/failure).
- Expected vs actual response.
- Whether a test row was created.
- Whether the test notification was received.
- Redacted screenshot or execution reference.

Do not include tokens, credentials, private webhook URLs, personal data, or full customer records in screenshots or reports.

## 5. Cloud comparison gate

Only after local tests pass:
- Import a fresh copy into a non-production n8n Cloud project.
- Reconfigure Cloud credentials independently; never copy credential secrets between environments.
- Repeat the core valid, invalid, duplicate, and provider-failure tests.
- Record local and Cloud n8n versions and any node-version/import warnings.

**Current status:** Source reviewed; all runtime test cases remain pending. Do not mark this workflow verified or production-ready yet.
