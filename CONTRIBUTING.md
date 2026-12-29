# Contributing

This repository is the organised home for the projects and workflow exports listed here. Keep each project self-contained instead of creating separate source, case-study or evidence folders.

## Project changes
1. Open an issue for major changes or new projects.
2. Work inside the relevant `projects/<project-slug>/` folder.
3. Keep the project's main `README.md`, code, tests, assets, data attribution and license together.
4. Use focused changes and lowercase kebab-case for new project folders.
5. Update the project index at `projects/README.md` when adding or renaming a project.
6. Preserve original copyright notices and third-party attributions.
7. Check local links, image paths and ZIP downloads.
8. Run the available local checks and report only tests actually performed.

## n8n workflows
Keep each workflow in `workflows/n8n/<workflow-slug>/` with its README, sanitized JSON export, architecture visual, unique card and ZIP. Follow the [workflow publishing guide](./docs/N8N-WORKFLOW-PUBLISHING.md), then update `workflows/README.md`.

## Security and licensing
Never commit API keys, tokens, passwords, private webhook URLs, customer records or confidential data. Do not add or replace a license without confirming ownership and third-party terms. A missing LICENSE file means no reuse permission is granted.

## Pull request checklist
- [ ] Project or workflow files are kept together in the correct folder.
- [ ] README, cards, links and downloads are updated.
- [ ] Existing licenses and attribution are preserved.
- [ ] No secrets or private data are included.
- [ ] Validation results are accurate.

See the [Security Policy](./SECURITY.md) and [Code of Conduct](./CODE_OF_CONDUCT.md).
