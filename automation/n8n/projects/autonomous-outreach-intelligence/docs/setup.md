# Setup — Autonomous Outreach Intelligence & Campaign Orchestrator

1. Use a separate non-production n8n workspace.
2. Import only the sanitized workflow JSON when it is published here.
3. Reconnect credentials in n8n; credentials are never stored in this repository.
4. Replace private IDs, emails, chat IDs, webhook URLs and environment-specific values with your own test values.
5. Review outbound HTTP requests, callback URLs, webhook authentication, rate limits and data retention.
6. Test with synthetic records. Check success and failure branches.
7. Capture actual execution evidence before marking the workflow tested.

Do not enable schedules or public webhooks until the review is complete.
