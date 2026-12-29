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


## Upload through the GitHub website

If you are adding a workflow directly on GitHub:

1. Open this repository and go to `workflows/n8n/`.
2. Select **Add file → Create new file** (or upload files if you already have them).
3. Use a new folder path, for example `workflows/n8n/my-new-workflow/README.md`. GitHub creates the folder from the file path.
4. Add the workflow's `workflow.json` and the required `workflow-card.svg` and `workflow-architecture.svg` files in the same folder.
5. If you already have a sanitised ZIP package, upload it into that same folder. GitHub's file editor does not generate the ZIP; it must be built separately.
6. Commit the files to the `main` branch with a clear message.
7. Update `workflows/README.md` with the new workflow's name, short description and links to its folder, JSON and ZIP.
8. Update the workflow count and node total in the collection overview only after checking the new export.

**Correct location:** new workflow folders belong inside `workflows/n8n/`, not directly inside `workflows/`.

## Ask for help with a new workflow

When preparing a new entry, provide the sanitised n8n JSON export and its workflow name. The repository maintainer can review the existing structure, prepare the documentation and required listing changes, and verify the GitHub files after publishing. Do not share passwords, API keys, access tokens, private webhook URLs or customer data in chat or in the repository.
