# RSS Lead Monitor V6 — Security Hardening Patch Plan

**Source reviewed:** `RSS Lead Monitor & Telegram Bot Hub (6).json` from the supplied workflow-library ZIP.  
**Status:** Patch guidance only. The original export has not been modified or published, and this patch has not been run in n8n.

## 1. Fail closed when the webhook token is missing

The current guard uses:

```js
const authOk = !requiredToken || providedToken === requiredToken;
```

This accepts every request if `SYSTEM_WEBHOOK_TOKEN` is unset or empty.

Replace it with:

```js
const requiredToken = String($vars?.SYSTEM_WEBHOOK_TOKEN || "").trim();
const providedToken = String(
  headers["x-webhook-token"] || headers["authorization"] || ""
)
  .replace(/^Bearer\\s+/i, "")
  .trim();

const authOk =
  requiredToken.length >= 32 &&
  providedToken.length > 0 &&
  providedToken === requiredToken;
```

Keep the existing `Auth Valid?` IF node connected so a false result follows the unauthorized response path. Configure a long, randomly generated secret in n8n Variables before enabling the webhook. Never put the secret in the workflow JSON, URL, README, or screenshots.

## 2. Remove caller-controlled callback URLs

The current HTTP Request URL expression accepts `$json.payload.callback_url`, which lets a caller influence where the workflow sends a request.

Replace the URL expression in **Dispatch External Automation** with:

```text
={{ $vars.AUTOMATION_WEBHOOK_URL }}
```

Do not accept a callback URL from the incoming webhook body. Configure the destination as an administrator-controlled n8n variable. Before enabling this node, verify that the configured URL is HTTPS and points to a destination explicitly approved by the workflow owner. For stronger protection, enforce an exact hostname allow-list at the workflow or network egress layer. If the destination is missing or not approved, stop the dispatch rather than falling back to a caller-supplied URL.

## 3. Enforce idempotency (not just generate a key)

The current guard creates a request ID when no idempotency key is supplied, then passes the value downstream. Passing a key alone does not prevent duplicate actions.

Recommended flow before any side-effecting dispatch:

1. Require a caller-supplied `x-idempotency-key` (or `body.idempotency_key`) for commands that trigger external actions.
2. Reject an empty key.
3. Atomically reserve the key in a persistent n8n Data Table or another store with a unique constraint.
4. If the key already exists, return the previously stored result or a duplicate response; do not dispatch again.
5. Store the final status/result after dispatch.
6. Define a retention period and cleanup policy.

Do not implement this as a simple read-then-write sequence unless the backing store guarantees atomic uniqueness; concurrent duplicate requests can otherwise pass together.

## 4. Safe validation checklist

- [ ] Missing `SYSTEM_WEBHOOK_TOKEN` causes an unauthorized response.
- [ ] Wrong token causes an unauthorized response.
- [ ] Correct token allows only the intended command path.
- [ ] Caller-supplied `callback_url` is ignored.
- [ ] Missing or unapproved `AUTOMATION_WEBHOOK_URL` prevents dispatch.
- [ ] Repeated idempotency key does not repeat side effects, including concurrent requests.
- [ ] No secrets or private URLs appear in exported JSON, execution screenshots, or documentation.
- [ ] Test with a non-production destination and dummy payloads first.

## Important

This is a static review and patch plan, not runtime validation. Do not label V6 secure, tested, or production-ready until the patched workflow has been imported and these checks have passed in a safe test environment.
