# Portfolio Project Structure

This repository separates public navigation, project documentation, source snapshots, original visual assets and workflow automation.

## Current folder map

| Path | Purpose | Maintenance rule |
|---|---|---|
| `README.md` | Main portfolio landing page | Keep navigation and metadata accurate |
| `TECHNOLOGY-CARDS.md` | Technology logo cards for 17 independent projects and showcase-only records | Documentation index only |
| `case-studies/` | Project case-study pages | One page per project; document purpose, stack, setup, downloads and limitations |
| `source/` | 17 source snapshots copied from independent repositories | Preserve source files, original notices and upstream folder identity |
| `independent/` | ILLI AI and Gyrus AI Agent showcase records | Link only; do not copy their source |
| `protected/` | Protected/excluded project records | Never delete, migrate or rewrite protected repositories |
| `assets/covers/` | Project-specific SVG cover visuals | One visual identity per project; verify every image path |
| `assets/diagrams/` | Showcase architecture and capability diagrams for ILLI AI, Gyrus AI Agent and NOORIX-AI contribution records | Static documentation visuals; NOORIX remains contribution-only |
| `source/<project>/portfolio-visuals/` | Per-project isometric hero, architecture and capability-card SVGs | Static visuals, not interactive 3D runtime demos |
| `candidates/` | Legacy compatibility pages | Retire only after every incoming link is updated and verified |
| `STRUCTURE.md` | This structure and ownership guide | Update after any directory migration |

## Source snapshot rules

- Each source snapshot lives in `source/<upstream-repository-slug>/`.
- Existing folder names intentionally preserve the canonical upstream repository slug. Do not rename these directories casually: ZIP-building scripts, download filenames and case-study references currently depend on them.
- Each of the 17 snapshots has a `POLICIES.md` file linking its license status, security guidance, contribution rules and privacy requirements.
- Existing upstream LICENSE files are preserved unchanged.
- If no LICENSE exists, the project is marked as all rights reserved until the owner confirms a license. Do not add a blanket MIT license.
- The original GitHub repository remains canonical for source history and future code changes.

## Evidence and screenshots

- The former top-level `evidence/` folder has been removed.
- Verified screenshots are stored beside the workflow or project they document.
- The three MRS Platform Tech Bot Hub screenshots now live in `automation/n8n/projects/mrs-platform-tech-bot-hub/screenshots/`.
- Unassigned YouTube and LinkedIn references are retained in `docs/references/unassigned-media.md`; do not attribute them until verified.
- Screenshots must be genuine, sanitized and described accurately. A workflow canvas is not proof of successful runtime execution.

## Ownership and exclusions

- ILLI AI and Gyrus AI Agent remain in their original repositories and are showcase-only.
- NOORIX-AI is described only as a contribution/collaboration, not as sole ownership.
- Forked repositories are excluded from the independent-project catalogue.
- Agentic AI Journey and other protected repositories are not part of this portfolio migration.

## Visual and animation limitation

GitHub README rendering supports static SVG/PNG/JPG images and animated GIFs, but it sanitizes embedded scripts and does not host interactive WebGL/Three.js scenes. This portfolio therefore uses project-specific isometric SVG cards and architecture diagrams that render reliably. They are static documentation visuals, not live 3D animations or runtime screenshots.

## Navigation

- [Project catalogue](./README.md)
- [Technology cards](./TECHNOLOGY-CARDS.md)
- [Case studies](./case-studies/README.md)
- [Source bundle index](./source/README.md)
- [Protected and excluded repositories](./protected/README.md)
- [License register](../docs/policies/PROJECT-LICENSE-REGISTER.md)
- [Contribution guide](../CONTRIBUTING.md)
- [Security policy](../SECURITY.md)
- [n8n publishing guide](../docs/N8N-WORKFLOW-PUBLISHING.md)
