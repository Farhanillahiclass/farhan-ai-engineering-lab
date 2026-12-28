# Projects folder structure

The project area separates portfolio navigation, canonical case studies, source bundles, showcase-only records, generated visuals and protected repositories.

## Folder map

| Path | Purpose | Policy |
|---|---|---|
| `README.md` | Main project catalogue and visual cards | Public navigation entry point |
| `TECHNOLOGY-CARDS.md` | Technology logo cards for 17 independent projects and showcase-only records | Documentation index only |
| `case-studies/` | Canonical documentation pages for individual project bundles and selected showcases | Update project descriptions and portfolio presentation here |
| `source/` | 17 approved independent project source bundles | Preserve source files and attribution; do not mix showcase-only repositories here |
| `independent/` | Showcase-only documentation for ILLI AI and Gyrus AI Agent | Link to canonical repositories; do not copy their source here |
| `protected/` | Protected/excluded repository records | Do not migrate, rename, edit or delete protected repositories |
| `assets/covers/` | Project-specific SVG cover visuals | Presentation assets only; they do not replace screenshots or prove runtime behaviour |
| `assets/diagrams/` | Showcase architecture and capability diagrams for ILLI AI, Gyrus AI Agent and NOORIX-AI contribution records | Static documentation visuals; NOORIX remains contribution-only |
| `source/<project>/portfolio-visuals/` | Per-project isometric hero, architecture and capability-card SVGs | Static visuals generated from documented project components; not interactive 3D runtime demos |
| `candidates/` | Legacy compatibility pages that link to the canonical case studies | Keep until old external and internal links have been retired |
| `source-repo-clone-plan.md` | Historical migration planning notes | Reference only; follow current portfolio policy if notes conflict |

## Source-of-truth rules

- The canonical project case-study pages live under `case-studies/`; the old `candidates/` paths are retained as lightweight compatibility links.
- The actual source bundles remain under `source/`. Each original project's README and files remain authoritative for technical setup.
- ILLI AI and Gyrus AI Agent remain in their original repositories. The `independent/` pages are showcase records only.
- NOORIX-AI is documented as a contribution/collaboration, not as sole ownership.
- Forked repositories are not included as original portfolio projects. Pakistani Punjabi Blindspot remains excluded.
- Agentic AI Journey and other protected repositories must not be copied or modified as part of this portfolio migration.

## Navigation

- [Project catalogue](./README.md)
- [Canonical case studies](./case-studies/README.md)
- [Source bundle index](./source/README.md)
- [Protected and excluded repositories](./protected/README.md)


## Visual and animation limitation

GitHub README rendering supports static SVG/PNG/JPG images and animated GIFs, but it sanitizes embedded scripts and does not host interactive WebGL/Three.js scenes. This portfolio therefore uses project-specific isometric 3D-style SVG cards and architecture diagrams that render reliably. They are not live 3D animations or runtime screenshots.
