# AI Engineering Collection

<p align="center">
  <img src="./assets/portfolio-hero.svg" alt="Muhammad Farhan — AI Engineering Collection" width="100%">
</p>

<p align="center"><strong>Muhammad Farhan</strong><br>AI/ML Student · n8n Workflow Automation Engineer · Junior Researcher</p>

<p align="center">
  <a href="./projects/README.md">Browse the Software & AI Collection</a> ·
  <a href="./workflows/README.md">Browse the Automation Workflow Collection</a> ·
  <a href="https://github.com/Farhanillahiclass">GitHub Profile</a>
</p>

**AI Engineering Collection** is a public technical reference library of software projects, machine-learning experiments, Python learning resources, scientific computing work and n8n automation workflow exports. Each entry should explain its purpose, internal design, implementation, setup, expected behaviour, validation status and known limitations.

This is not a claim that every item is a finished commercial product. Some entries are learning projects, prototypes, experiments or reusable workflow starting points. Their maturity and verification status must be judged from their own documentation and evidence.

## Collection overview

| Area | Included material | Browse |
|---|---|---|
| **17 software and AI projects** | Python applications, machine learning, computer vision, scientific computing, data analysis and learning resources. | [Project collection](./projects/README.md) |
| **17 n8n workflow exports · 481 nodes** | Lead research, CRM, content publishing, messaging, monitoring and operational automation. | [Workflow collection](./workflows/README.md) |
| **Independent repositories** | Larger projects maintained in their own repositories, linked below rather than copied here. | [Related repositories](#independent-project-repositories) |

## How each entry should be understood

Every project or workflow should provide enough information for a reader to answer these questions:

1. **Purpose:** What problem or use case does it address?
2. **Scope:** What is included, and what is deliberately outside its scope?
3. **Architecture:** What are the main components and how does information move between them?
4. **Implementation:** Which important files, modules, nodes or functions perform the work?
5. **Technology:** Which languages, libraries, platforms and external services are used, and what are they used for?
6. **Inputs and outputs:** What data or events are accepted, and what result is produced?
7. **Setup and operation:** What prerequisites, configuration and commands are required?
8. **Validation:** What has been checked, and what evidence supports that status?
9. **Limitations and risks:** What is incomplete, environment-dependent, untested or unsafe to enable without review?
10. **Reuse:** What must a reader change before using the code or workflow in their own environment?

Where a detail is not established by source code, configuration or test evidence, documentation should label it as unknown or requiring verification instead of guessing.

## Independent project repositories

These projects have their own repositories and histories. They are referenced here, not copied into this collection.

| Repository | Technical focus |
|---|---|
| [ILLI AI](https://github.com/Farhanillahiclass/illi-ai-assistant) | Local-first assistant, productivity tools, Flask dashboard and optional YOLO26n vision support. [PyPI package](https://pypi.org/project/illi-ai-professional/) |
| [GYRUS AI Agent](https://github.com/Farhanillahiclass/gyrus-ai-agent) | Desktop assistant with voice/text interaction, tool routing and productivity workflows. |
| [NOORIX AI](https://github.com/Farhanillahiclass/NOORIX-AI) | Offline-first accessibility research prototype using YOLO26n, OpenCV, OCR and local speech components. |
| [Agentic AI Journey](https://github.com/Farhanillahiclass/agentic-ai-journey) | Separate learning, study-notes and course-progress repository. |
| [FlowForge AI](https://github.com/Farhanillahiclass/FlowForge-AI) | Modular n8n orchestration system with 20 reusable business workflows, a workflow gallery and deployment/validation documentation. |
| [CIVID Dataset](https://github.com/Farhanillahiclass/CIVID-Civilian-Impact-Verified-Incident-Dataset) | Source-verified civilian-impact research dataset with source provenance, uncertainty handling and data-licensing notes. |

## Technology areas

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="n8n">
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow">
  <img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white" alt="ONNX">
</p>

<sub>These badges indicate technologies represented in the documented work. They are not certifications or claims of equal proficiency across every tool.</sub>

## Validation and evidence policy

Technical status must be described precisely:

- **Source reviewed** means relevant files were inspected; it does not prove the application runs.
- **Static validation passed** means a defined structural or syntax check passed; it does not prove external integrations work.
- **Locally tested** should identify the command, environment and test result where available.
- **Integration tested** should identify the connected services and test conditions.
- **Production deployed** should only be stated when a real deployment and its operating context are documented.

For n8n exports, JSON parsing and structural checks do not prove that credentials, APIs, triggers, callbacks or downstream services work. Public exports are inactive starting points. Import them into a separate test workspace, inspect every node, configure your own credentials, replace private identifiers and URLs, and test using synthetic data before enabling schedules, webhooks or outbound actions.

For software projects, read the project guide before installing dependencies or running code. Check dataset requirements, environment assumptions, external downloads, licences and security implications. Never run unfamiliar code with secrets or privileged access.

## Repository structure

- [Projects](./projects/README.md) — 17 software, AI, learning and scientific-computing entries.
- [Workflows](./workflows/README.md) — 17 n8n workflow exports and their guides.
- [Assets](./assets/) — collection-level visual assets.
- [Docs](./docs/) — publishing and maintenance guidance.
- [Contributing](./CONTRIBUTING.md) · [Security](./SECURITY.md) · [Code of Conduct](./CODE_OF_CONDUCT.md).

## Explore and connect

[GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper) · [Kaggle](https://www.kaggle.com/muhammadfarhanmrs)

---

<p align="center"><sub>Maintained by Muhammad Farhan · Explore · Understand · Verify · Reuse Responsibly</sub></p>
