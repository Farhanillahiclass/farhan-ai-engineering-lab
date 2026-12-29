# Publish an n8n Workflow

Every workflow lives in one folder: `workflows/n8n/<workflow-slug>/`.

Required files are `README.md`, `workflow.json`, `workflow-card.svg` and `workflow-architecture.svg`. Add sanitized screenshots only when they genuinely help. The ZIP is generated inside the same folder.

## Future workflow process

1. Create a lowercase kebab-case folder under `workflows/n8n/`.
2. Add an uncredentialed, inactive `workflow.json`.
3. Write the README beside the JSON. Explain purpose, trigger, nodes, integrations, credential setup, permissions, test steps and limitations.
4. Add a distinct workflow card and architecture map.
5. Remove credentials, tokens, private webhook URLs and real customer data.
6. Test with dummy data in a separate n8n workspace.
7. Run:

```powershell
python scripts/validate-n8n-exports.py
python scripts/build-audit-n8n-zips.py
```

8. Add one link to `workflows/README.md`.

The ZIP is generated inside the workflow folder. There is no separate build or downloads folder.

## Security

Never commit live credentials, passwords, OAuth tokens, private webhook URLs, real customer records or confidential payloads. Static JSON validation is not proof of successful runtime execution. Reconnect credentials in your own n8n workspace and review every node before activation.

[Open the workflow library](../workflows/README.md)
