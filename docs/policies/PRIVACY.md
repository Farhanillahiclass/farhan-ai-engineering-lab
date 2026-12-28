# Privacy and Data Handling Policy

This repository is public. Publish only information intended for public access.

## Never commit
- API keys, access tokens, passwords, private keys or session cookies.
- Private webhook URLs or credential-bearing connection strings.
- Customer records, private messages or confidential business data.
- Screenshots exposing account details, personal contact information or private dashboards.

## Screenshots and evidence
Use genuine screenshots that do not expose private data. Label evidence accurately: a workflow canvas is not proof of successful execution. Do not edit screenshots to fabricate results.

## n8n exports
Inspect credential references, headers, query parameters, expressions, webhook paths and sample payloads. Replace secrets and private data with safe placeholders. Store credentials in n8n's credential manager, never in exported workflow JSON.

If private information is published, remove or restrict the material and rotate exposed credentials immediately.
