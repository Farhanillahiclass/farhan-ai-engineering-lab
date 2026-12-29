# Contributing

Thank you for your interest in improving this collection. Contributions should make the projects, workflow exports, or documentation clearer, safer, and easier to verify.

This repository is the organised home for the projects and workflow exports listed here. Keep each project self-contained instead of creating separate source, case-study or evidence folders.

## Ways to contribute

- Report reproducible bugs, broken links, or unclear documentation.
- Suggest focused improvements to an existing project or workflow.
- Improve setup instructions, examples, tests, or accessibility.
- Share validation results with the exact command, environment, and outcome.
- Propose a new project or workflow that fits the collection's scope.

## Before making a change

1. Search existing issues and discussions to avoid duplicate reports.
2. For a major change or a new project, open an issue first to discuss scope and fit.
3. Read the [Code of Conduct](./CODE_OF_CONDUCT.md) and [Security Policy](./SECURITY.md).
4. Keep the proposed change focused and explain the problem it solves.

## Project changes

1. Work inside the relevant `projects/<project-slug>/` folder.
2. Keep the project's main `README.md`, code, tests, assets, data attribution and license together.
3. Use focused changes and lowercase kebab-case for new project folders.
4. Update the project index at `projects/README.md` when adding or renaming a project.
5. Preserve original copyright notices and third-party attributions.
6. Check local links, image paths and ZIP downloads.
7. Run the available local checks and report only tests actually performed.

## n8n workflows

Keep each workflow in `workflows/n8n/<workflow-slug>/` with its README, sanitized JSON export, architecture visual, unique card and ZIP. Follow the [workflow publishing guide](./docs/N8N-WORKFLOW-PUBLISHING.md), then update `workflows/README.md`.

Workflow exports should not contain credentials or private production values. Describe required configuration and testing clearly; static validation does not prove that live integrations work.

## Pull request process

- Use a clear title and explain what changed and why.
- Link the related issue when one exists.
- Include screenshots only when they help explain a visual change.
- List the checks you actually ran and their results.
- Keep unrelated formatting or file changes out of the pull request.
- Be ready to revise a contribution after review.

Submitting a pull request does not guarantee acceptance or merging. Changes are reviewed for relevance, clarity, licensing, security, maintainability, and supporting evidence.

## Security and licensing

Never commit API keys, tokens, passwords, private webhook URLs, customer records or confidential data. Use synthetic or public test data in examples. Do not add or replace a license without confirming ownership and third-party terms. A missing LICENSE file means no reuse permission is granted.

For a suspected vulnerability or exposed secret, do not publish sensitive details in an issue or pull request. Follow the private reporting instructions in the [Security Policy](./SECURITY.md).

## Pull request checklist

- [ ] The change is focused and belongs in the correct folder.
- [ ] README, cards, links and downloads are updated where needed.
- [ ] Existing licenses and attribution are preserved.
- [ ] No secrets or private data are included.
- [ ] Validation results are accurate and reproducible.
- [ ] The Code of Conduct has been followed.

See the [Security Policy](./SECURITY.md) and [Code of Conduct](./CODE_OF_CONDUCT.md).
