# Projects folder structure

This folder separates the portfolio catalogue, case-study documentation, original source bundles and projects that must remain in their own repositories.

## Folder map

| Path | Purpose | Policy |
|---|---|---|
| `README.md` | Main project catalogue and visual cards | Public navigation entry point |
| `candidates/` | Historical folder name for individual project case-study pages | Treat these as curated documentation pages; the folder name does not mean the listed project is unapproved |
| `source/` | The 17 approved independent project source bundles | Preserve original project files and their attribution; do not mix showcase-only repos here |
| `independent/` | Showcase records for projects that remain in their own repositories | Link to canonical repositories; do not copy their source here |
| `protected/` | Protected/excluded repository records | Do not migrate, rename, edit or delete protected repositories |
| `assets/covers/` | Generated SVG cover visuals used by project cards | Presentation assets only; they do not replace screenshots or prove runtime behaviour |
| `source-repo-clone-plan.md` | Historical migration planning notes | Reference only; follow current portfolio policy if notes conflict |

## Source-of-truth rules

- Each source bundle is kept under `source/`; the original project README and project files remain authoritative for technical setup.
- Each case-study page under `candidates/` explains the project and links to its prepared ZIP. It is documentation, not a second source tree.
- ILLI AI and Gyrus AI Agent are showcase-only; their source stays in their original GitHub repositories.
- NOORIX-AI is documented as a contribution/collaboration, not as sole ownership.
- Forked repositories are not included as original portfolio projects. The Pakistani Punjabi Blindspot fork remains excluded.
- Agentic AI Journey, NOORIX-AI and other protected repositories must not be copied or modified as part of this portfolio migration.

## Why the historical `candidates/` path is retained

The current README links, download instructions and project tooling reference this path. Renaming it without a complete path-reference migration could break links. The folder is documented here as the case-study library; a future rename should update and validate every internal link and script reference in one atomic change.
