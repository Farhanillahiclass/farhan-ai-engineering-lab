# n8n Archive — Static Structure Check

Date: 28 December 2026.

## Scope
- `recovered_workflows.zip`: 28 JSON files (26 populated workflow exports and 2 empty shells/manifests), plus one .n8n export and one .data file.
- `palestine_latest.zip`: 6 populated JSON workflow exports.
- Total: 32 populated JSON workflow exports inspected for JSON parsing, node counts, connection references and obvious isolated functional nodes.

## Summary
- All 32 populated JSON exports parsed successfully.
- 31 of 32 populated exports had no obvious isolated non-trigger functional nodes in a basic static graph scan.
- The 18-node `Palestine History Daily Post (Real photos)` variant in the older recovered backup has four isolated non-trigger nodes: Search Wikimedia Commons Photos, Build Final Caption, Download Real Photo and Email Post With Instagram Button. This reinforces the decision not to use it as the latest source.
- The latest 19-node Palestine export from `palestine_latest.zip` has no obvious isolated non-trigger functional nodes in this basic scan.
- The latest 21-node MRS Bot Hub export has no obvious isolated non-trigger functional nodes in this basic scan.
- The latest 86-node RSS V6 export has no obvious isolated non-trigger functional nodes in this basic scan.

## Important interpretation
A node-connection scan is not an n8n runtime test. It cannot prove expressions resolve, credentials work, APIs respond, data schemas match, branches are reachable, callbacks are valid, or external side effects succeed.

A simple credential-pattern scan is not a reliable secret detector. Known earlier findings remain important:
- Next Apply WhatsApp variant contained a credential-like token in a request URL; do not publish it and rotate the token if genuine.
- CV Job Hunter contains personal configuration values; sanitize before publication.
- RSS V6 still has documented fail-open webhook authentication, caller-influenced callback URL, and missing persistent idempotency/rate-limit enforcement in the latest JSON.
- Other exports may contain private identifiers or secrets not caught by static pattern checks; review every candidate before publication.

## Release decision
No raw workflow JSON was uploaded to the public portfolio in this step. Keep source archives private until the selected export has been reviewed, sanitized, imported into a separate test workspace, and validated with execution evidence.
