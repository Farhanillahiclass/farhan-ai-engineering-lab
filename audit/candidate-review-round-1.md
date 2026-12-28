# Candidate Review — Round 1

**Review date:** 2026-12-28  
**Review level:** README and repository-root structure inspection. This is not a complete source-code audit or runtime test.

## Strong initial candidates

### 1. FlowForge-AI
Repository: https://github.com/Farhanillahiclass/FlowForge-AI

**Observed evidence**
- README describes 20 reusable n8n business workflows.
- Includes a parent/child orchestration design, ingress and request processing, a central error handler, workflow catalog, setup guides, quality guidance, and a searchable gallery.
- Root contains `workflows/`, `system/`, `docs/`, `site/`, `tests/`, `scripts/`, and a validation guide.
- README clearly states that exports require import, credentials, configuration, and acceptance testing before production use.

**Initial assessment:** High-priority automation showcase candidate.

**Pending checks**
- Inspect workflow JSON files and count canonical exports.
- Validate JSON structure and node references.
- Check for credentials, tokens, private URLs, pinned personal data, and other secrets.
- Review licensing and workflow-specific setup notes.
- Test selected workflows safely in an isolated test workspace before describing them as working or production-ready.
- Do not depend on GitHub Actions for new portfolio validation; prefer local checks. Existing FlowForge files remain untouched.

### 2. Tech Stack Recommender
Repository: https://github.com/Farhanillahiclass/tech-stack-recommender

**Observed evidence**
- Python package-style structure with `src/`, `tests/`, `examples/`, `pyproject.toml`, and a dataset.
- README describes TF-IDF and cosine similarity implemented using the Python standard library.
- Includes CLI and Python API examples and unit-test instructions.
- README identifies MIT licensing.

**Initial assessment:** Strong candidate for the AI/ML and Python projects section.

**Pending checks**
- Inspect implementation and tests.
- Run unit tests locally.
- Confirm README examples match actual behavior.
- Review dataset provenance and license.

### 3. TaskFlow CLI
Repository: https://github.com/Farhanillahiclass/taskflow-cli

**Observed evidence**
- README describes a layered Python CLI application.
- Root includes `src/`, `tests/`, `data/`, `screenshots/`, `report.md`, and dependency metadata.
- README describes task CRUD, filtering, sorting, JSON persistence, and unit tests.
- README identifies MIT licensing.

**Initial assessment:** Strong candidate for Python/software-engineering showcase.

**Pending checks**
- Inspect code, tests, and sample data.
- Confirm the test count and run tests locally.
- Check whether `data/tasks.json` contains personal or sample data that should not be published.
- Review screenshot quality and documentation accuracy.

## Other candidates reviewed

### 4. AI-Sales-Outreach-Agent-Make
Repository: https://github.com/Farhanillahiclass/AI-Sales-Outreach-Agent-Make

README describes a Make.com AI sales outreach and lead qualification automation with a blueprint JSON and shared template. Potentially useful in the automation showcase.

**Pending checks:** Inspect the blueprint for embedded account identifiers, connection references, private data, or secrets; verify the template link and clarify which steps are automated versus requiring human review. Do not import or run it against real contacts during audit.

### 5. Student Performance — EDA & Feature Engineering
Repository: https://github.com/Farhanillahiclass/student-performance-eda-feature-engineering

README describes a notebook-based EDA and feature-engineering project, with a dataset, charts, and a report.

**Pending checks:** Inspect notebook outputs, data provenance, calculations, and report consistency. Avoid presenting correlation as proof of causation.

### 6. Edu Opportunities Alert Bot
Repository: https://github.com/Farhanillahiclass/edu-opportunities-alert-bot

README describes a Python bot that gathers scholarship/course updates and sends messages using WhatsApp Web automation.

**Initial assessment:** Possible automation case study, but needs careful review before showcasing.

**Pending checks:** Inspect source for reliability, privacy, session handling, and service terms. Do not publish group identifiers, session information, or private data. Do not test against real groups or contacts.

## Current shortlist — provisional only

1. FlowForge-AI — automation showcase.
2. Tech Stack Recommender — Python/AI recommendation project.
3. TaskFlow CLI — Python engineering project.
4. AI-Sales-Outreach-Agent-Make — automation case study, subject to safe review.
5. Student Performance EDA — data analysis project, subject to notebook review.

Edu Opportunities Alert Bot remains under review.

## Scope reminders

- ILLI AI and Gyrus AI Agent remain independent featured projects and are not migration candidates.
- NOORIX-AI and agentic-ai-journey remain protected and untouched.
- CIVID remains excluded.
- pakistani-punjabi-blindspot remains retained.
- No source repository has been modified by this review.
- No candidate has been copied into the portfolio.
- No workflow has been imported, executed, or declared production-ready.
