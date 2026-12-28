# RSS Lead Monitor V6 — Security Hardening Patch Plan

**Source reviewed:** `RSS Lead Monitor & Telegram Bot Hub (6).json` from the supplied workflow-library ZIP.  
**Static structure:** 86 total nodes: 56 functional nodes and 30 sticky notes.  
**Status:** Patch guidance only. The original export has not been modified or published, and no patch has been run in n8n.

## 1. Fail closed when the webhook token is missing

The **Webhook Security & Idempotency Guard** currently calculates:

```js
const authOk = !requiredToken || providedToken === requiredToken;
```

This accepts requests when `SYSTEM_WEBHOOK_TOKEN` is unset or empty.

Use a fail-closed check instead:

```js
const requiredToken = String($vars?.SYSTEM_WEBHOOK_TOKEN || "").trim();
const providedToken = String(
  headers["x-webhook-token"] || headers["authorization"] || ""
)
  .replace(/^Bearer\s+/i, "")
  .trim();

const authOk =
  requiredToken.length >= 32 &&
  providedToken.length > 0 &&
  providedToken === requiredToken;
```

Keep the **Auth Valid?** IF node connected so false results go to **Respond Unauthorized**. Configure a long, randomly generated secret in n8n Variables. Never put it in workflow JSON, URLs, README files, or screenshots.

## 2. Remove caller-controlled callback URLs and the public fallback

The **Dispatch External Automation** node currently resolves its URL in this order:
- `$json.payload.callback_url`
- `$vars.AUTOMATION_WEBHOOK_URL`
- a public HTTP test endpoint fallback

The incoming payload must not control the destination, and a production workflow should not silently fall back to a public test endpoint.

Replace the URL expression with:

```text
={{ $vars.AUTOMATION_WEBHOOK_URL }}
```

Add a validation step before dispatch. Require a non-empty HTTPS URL and an exact approved hostname. If validation fails, stop and return a controlled configuration error. For stronger protection, enforce an egress allow-list outside the workflow too. Do not rely on a string-prefix check for hostname validation.

## 3. Enforce idempotency rather than merely carrying a key

The guard currently creates a random request ID when the caller does not supply an idempotency key:

```js
idempotency_key: idempotencyKey || requestId
```

This makes every keyless retry look new. The key is carried downstream, but the inspected guard does not reserve it or check for an existing completed/in-progress request.

Recommended flow before any side effect:
1. Require a caller-supplied `x-idempotency-key` or `body.idempotency_key` for actions that dispatch external work.
2. Reject an empty key.
3. Atomically reserve the key in persistent storage with a uniqueness guarantee.
4. Return a duplicate/in-progress response when the key already exists; do not dispatch again.
5. Persist the final status and result.
6. Define retention and cleanup rules.

A non-atomic read-then-write sequence is insufficient because concurrent duplicates can both pass.

## 4. The current bot rate-limit node is not a real rate limiter

The **Bot Rate-Limit & Session Guard** computes a status using the time difference between `requestedAt` and the current time. The inspected code does not maintain request counters or persist a per-user bucket. Its `ALLOWED` / `DEBOUNCED_CHECK` label should not be described as enforcing a five- or fifteen-second rate limit.

Implement a persistent per-user/per-action counter or token bucket with atomic updates, explicit expiry, and a clear rejection route. Until then, document this node as a timestamp-skew/debounce check only.

## 5. Dead-letter replay needs an operational safety gate

The workflow builds a replay queue payload and calculates exponential backoff, but the inspected code alone does not establish durable queue storage, a scheduler, retry limits, or a safe replay approval gate.

Before enabling replay:
- persist dead-letter records;
- cap retry attempts and move exhausted items to a terminal state;
- verify that replay cannot bypass authentication, idempotency, or destination allow-list checks;
- prevent replay of sensitive payloads into logs or Telegram messages;
- require an operator-controlled replay action for high-impact operations.

## 6. Validation checklist

- [ ] Missing `SYSTEM_WEBHOOK_TOKEN` is rejected.
- [ ] Wrong token is rejected.
- [ ] Correct token reaches only the intended command path.
- [ ] Caller-supplied `callback_url` is ignored.
- [ ] Missing, non-HTTPS, or unapproved `AUTOMATION_WEBHOOK_URL` prevents dispatch.
- [ ] Repeated and concurrent idempotency keys do not repeat side effects.
- [ ] Bot rate limits are enforced by persistent state, not only timestamp comparison.
- [ ] Dead-letter replay has persistence, bounded retries, and security checks.
- [ ] No credentials, personal identifiers, or private destination URLs appear in exports or screenshots.
- [ ] Test with dummy data and a non-production destination first.

## Important

This is a static review and patch plan, not runtime validation. Do not label V6 secure, tested, or production-ready until the patched workflow has been imported and the checks above have passed in a safe test environment. The source JSON in the supplied archive remains unchanged.


## 7. Runtime evidence — 28 December 2026

The user supplied an n8n Executions screenshot showing the workflow published and the latest visible execution marked **Succeeded**.

| Field | Screenshot evidence |
|---|---|
| Execution timestamp | 28 Dec 2026, 12:13:09 GMT+5 |
| Status | Succeeded |
| Duration | 18.665 seconds |
| Displayed data size | 690 KB |
| Execution ID | #133 |
| Earlier visible executions | Also marked Succeeded |

This is evidence that the selected execution completed successfully in the user's n8n instance. It does **not** prove every branch, Telegram callback action, webhook security condition, failure path, or replay path was exercised. The screenshot is execution evidence, not a security certification or proof of production readiness.

## 8. Latest uploaded JSON cross-check

The user also supplied `RSS Lead Monitor & Telegram Bot Hub (8).json`. Static inspection confirms:

- 86 nodes total, including 30 sticky notes (56 functional nodes).
- The export is marked active in its JSON metadata.
- The webhook guard still uses the permissive `!requiredToken || providedToken === requiredToken` check.
- External dispatch still allows a caller-provided `payload.callback_url` and retains a public `httpbin.org/post` fallback.
- The Telegram session guard still calculates timestamp skew; it does not persist or enforce a per-user request counter.
- Dead-letter replay preparation still constructs a queued replay payload and backoff metadata; the JSON alone does not establish durable queue storage or a controlled replay worker.

The latest upload therefore does not remove the security issues listed above. Its original JSON remains unchanged. The successful execution screenshot does not invalidate these static findings.
