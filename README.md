# AI Engineering Collection

<p align="center">
  <img src="./assets/hero-v3.svg" alt="Muhammad Farhan — AI Engineering Collection" width="100%">
</p>

<p align="center">
  <strong>Muhammad Farhan</strong><br>
  AI/ML Student · n8n Workflow Automation Engineer · Junior Researcher
</p>

<p align="center">
  <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/tree/main/projects"><strong>Explore Projects</strong></a>
  ·
  <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/tree/main/workflows"><strong>Explore n8n Workflows</strong></a>
  ·
  <a href="https://github.com/Farhanillahiclass"><strong>GitHub Profile</strong></a>
</p>

A curated, documented collection of software projects, AI and machine-learning experiments, Python learning resources, scientific-computing work, and reusable n8n workflow exports.

This repository brings together project snapshots and technical documentation in one place. It is a **learning and engineering reference collection**, not a claim that every item is a finished commercial product. Some entries are prototypes, experiments, educational projects, or workflow starting points. Read each project's documentation and validation notes before using it.

<div align="center">

<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab">
  <img src="./assets/collection-navigation-v3.svg" width="100%" alt="Collection navigator: 17 projects, 17 workflows and 5 independent repositories">
</a>

<p>
  <a href="./projects/README.md"><strong>🧩 BROWSE PROJECTS ↗</strong></a>
  &nbsp; · &nbsp;
  <a href="./workflows/README.md"><strong>🔁 EXPLORE WORKFLOWS ↗</strong></a>
  &nbsp; · &nbsp;
  <a href="#independent-projects"><strong>🌐 INDEPENDENT REPOSITORIES ↗</strong></a>
</p>

<p>
  <a href="./CONTRIBUTING.md">Contributing Guidelines</a>
  &nbsp; · &nbsp;
  <a href="./SECURITY.md">Security Policy</a>
</p>

</div>

---

## At a glance

| Collection | What it contains | Open |
|---|---|---|
| **17 software and AI projects** | Python applications, ML experiments, computer vision, data analysis, scientific computing, and learning resources. | [Browse projects](./projects/README.md) |
| **17 n8n workflow exports** | Business automation, lead operations, research, publishing, messaging, and monitoring workflows. | [Browse workflows](./workflows/README.md) |
| **5 independent public repositories** | Larger or separately maintained public projects that retain their own repositories and histories. | [See independent projects](#independent-projects) |

## Featured 4

Start with these four highlighted entries for a quick view of the collection's applied software, AI, and automation work.

| Featured entry | Type | Why explore it |
|---|---|---|
| [Phishing URL Detector](./projects/phishing-url-detector/) | Software · Cybersecurity · ML | A Streamlit URL-classification application using 31 lexical and host-based features with a distance-weighted KNN model; it does not inspect webpage content. |
| [Smart Vision Assistant Pro](./projects/smart-vision-assistant/) | Computer vision | A notebook workflow combining Tesseract OCR, OpenCV MobileNet-SSD object detection, and Haar Cascade fallback. |
| [AI Lead Research & Outreach](./workflows/n8n/ai-lead-research-outreach/) | n8n · AI automation | A 71-node workflow design for lead discovery, research, human-reviewed outreach drafts, reply classification, and follow-ups. |
| [Autonomous Outreach Intelligence](./workflows/n8n/autonomous-outreach-intelligence/) | n8n · Agentic automation | A 40-node orchestration design covering lead intake, research, human review, sending safeguards, event handling, and provider routing. |

**Important:** The workflow exports are inactive starting points, not verified live integrations. Read each guide and test safely before configuring external services.

## Start here

- **Want to explore the code?** Start with the [software and AI project index](./projects/README.md).
- **Want to inspect automation designs?** Start with the [n8n workflow index](./workflows/README.md).
- **Want a standalone project copy?** Use the ZIP download link in the relevant project or workflow entry.
- **Want to understand how an item works?** Read its dedicated README before opening the source files.
- **Want to reuse a workflow?** Import it into a separate test workspace, configure your own credentials, and test it with synthetic data before enabling it.

## Software and AI projects

The project collection contains 17 standalone entries:

| Project | Area | Summary |
|---|---|---|
| [AI Sales Outreach Agent](./projects/ai-sales-outreach-agent/) | AI automation | Make.com sales workflow for lead intake, company research, qualification, calendar availability, human-reviewed email drafts, and Slack notifications. |
| [Bacterial Growth & Diffusion Simulator](./projects/bacterial-growth-diffusion-simulator/) | Scientific computing | Python/SciPy simulations of logistic population growth and Fickian diffusion. |
| [WhatsApp Automation MVP](./projects/whatsapp-automation-mvp/) | Automation | Flask dashboard and WhatsApp Cloud API webhook integration, with a separate legacy Streamlit interface. |
| [Education Opportunities Alert Bot](./projects/education-opportunities-alert-bot/) | Automation | RSS and Google News opportunity collection with duplicate filtering and WhatsApp Web delivery; configuration gaps are documented. |
| [Exoplanet Detection](./projects/exoplanet-detection/) | Deep learning | TensorFlow/Keras 1D-CNN notebook for Kepler light-curve classification. |
| [Galaxy Classification](./projects/galaxy-classification/) | Machine learning | SDSS photometry and redshift features with a Random Forest classification notebook. |
| [Iris KNN Classifier](./projects/iris-knn-classifier/) | Machine learning | Scikit-learn pipeline using feature scaling and K-nearest neighbours. |
| [Loan Approval Classifier](./projects/loan-approval-classifier/) | Data science | Educational loan-status classification and model evaluation; not a real lending system. |
| [Phishing URL Detector](./projects/phishing-url-detector/) | Cybersecurity · ML | Streamlit URL classification using 31 lexical and host-based features with a distance-weighted KNN model; it does not inspect webpage content. |
| [Python Programming](./projects/python-programming/) | Python learning | Introductory and module-based Jupyter notebooks with practice files. |
| [Python Core & Advanced Handbook](./projects/python-core-handbook/) | Python learning | Multi-chapter handbook with lessons, notebooks, scripts, and exercises. |
| [Quantum Star Simulation](./projects/quantum-star-simulation/) | Quantum computing | Qiskit/Aer educational quantum-state simulation, not a validated astrophysical model. |
| [PyGuide AI](./projects/pyguide-ai/) | AI assistant | Knowledge-based assistant for Python learning. |
| [Smart Vision Assistant Pro](./projects/smart-vision-assistant/) | Computer vision | Notebook workflow using Tesseract OCR, OpenCV MobileNet-SSD, and Haar Cascade fallback. |
| [Student Performance Analysis](./projects/student-performance-analysis/) | Data science | Dataset cleaning, exploratory analysis, charts, and feature engineering. |
| [TaskFlow CLI](./projects/taskflow-cli/) | Python · CLI | Command-line task manager with JSON persistence, filtering, sorting, and unit tests. |
| [Tech Stack Recommender](./projects/tech-stack-recommender/) | Machine learning | Standard-library content-based recommender using TF-IDF and cosine similarity. |

For complete setup instructions, source layout, ZIP downloads, and project-specific limitations, use the [full project index](./projects/README.md).

## n8n workflow collection

The automation collection contains **17 workflow JSON exports with 481 nodes in total**. The workflows cover:

- AI-assisted content drafting, review, and publishing
- Lead discovery, enrichment, qualification, and outreach preparation
- CRM reporting and sales intelligence
- Job-search and CV-based matching
- Telegram and Slack notifications
- Website monitoring and operational alerts
- Business operations, inventory, and order handling
- Research and information collection

Open the [workflow collection index](./workflows/README.md) for the complete inventory, individual workflow guides, and ZIP downloads.

### Workflow safety and validation

The published workflow exports are inactive starting points. Static checks have confirmed that the 17 JSON files parse, contain 481 nodes in total, have unique node names and IDs within each workflow, and have no dangling connection targets. These checks do **not** prove that credentials, APIs, callbacks, node versions, external services, or live executions work.

Before using a workflow:

1. Read its dedicated README and inspect every node.
2. Import it into a separate test workspace.
3. Configure your own credentials and replace example or environment-specific values.
4. Use synthetic test data first.
5. Review all outbound messages and external actions.
6. Keep schedules, webhooks, and publishing actions disabled until testing is complete.

Never commit credentials, API keys, private tokens, personal data, or production webhook URLs.

## Independent projects

The following public projects are maintained separately. Their original repositories and histories remain the source of truth; they are linked here rather than copied into this collection. Private repositories are intentionally not listed here.

| Project | Repository | Focus |
|---|---|---|
| **ILLI AI** | [illi-ai-assistant](https://github.com/Farhanillahiclass/illi-ai-assistant) | Local-first assistant, productivity tools, Flask dashboard, and optional vision support. [PyPI package](https://pypi.org/project/illi-ai-professional/) |
| **GYRUS AI Agent** | [gyrus-ai-agent](https://github.com/Farhanillahiclass/gyrus-ai-agent) | Desktop assistant with voice/text interaction, tool routing, and productivity workflows. |
| **Agentic AI Journey** | [agentic-ai-journey](https://github.com/Farhanillahiclass/agentic-ai-journey) | Separate learning, study-notes, assignment, and course-progress repository. |
| **CIVID Dataset** | [CIVID-Civilian-Impact-Verified-Incident-Dataset](https://github.com/Farhanillahiclass/CIVID-Civilian-Impact-Verified-Incident-Dataset) | Research dataset with source provenance, uncertainty handling, and data-licensing notes. |
| **FlowForge AI** | [FlowForge-AI](https://github.com/Farhanillahiclass/FlowForge-AI) | Modular n8n orchestration system with reusable business workflows, a workflow gallery, and deployment/validation documentation. |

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

These badges indicate technologies represented in the collection. They are not certifications or claims of equal proficiency across every tool.

## How validation is reported

Project status should be interpreted carefully:

- **Source reviewed** means relevant files were inspected; it does not prove that an application runs.
- **Static validation passed** means a defined syntax or structural check passed; it does not prove external integrations work.
- **Locally tested** should identify the command, environment, and result.
- **Integration tested** should identify the connected services and test conditions.
- **Production deployed** should only be stated when a real deployment and its operating context are documented.

Where a capability or test result is not established by source code or evidence, the project documentation should say that it requires verification rather than make assumptions.

## Repository structure

- `projects/` — 17 software, AI, learning, and scientific-computing project packages.
- `workflows/` — 17 n8n workflow exports and their guides.
- `assets/` — collection-level visual assets.
- `scripts/` — repository utility and maintenance scripts.
- `docs/` — repository maintenance and publishing guidance.
- `CONTRIBUTING.md` — contribution and maintenance guidance.
- `SECURITY.md` — security reporting policy.
- `CODE_OF_CONDUCT.md` — community standards.
- `LICENSE` — repository licence and reuse terms.

## Responsible use

Check each project's licence, dependencies, data sources, environment assumptions, and security implications before running or redistributing it. Some projects require datasets or services that are not included in the ZIP. Do not use educational models as substitutes for qualified professional decisions, and do not enable automation that sends messages, changes records, or publishes content without understanding its effects.

## Community and contributions

Ideas, careful reviews, documentation improvements, and reproducible bug reports can help this collection become more useful.

You can contribute by:

- Reporting a broken link, unclear instruction, or reproducible issue.
- Suggesting a practical improvement to an existing project or workflow.
- Improving setup steps, explanations, examples, or accessibility.
- Sharing validation results with the exact command, environment, and outcome.
- Proposing a new project or workflow that fits the collection's scope.

### How to get involved

1. Read the [Contributing Guidelines](./CONTRIBUTING.md) and [Code of Conduct](./CODE_OF_CONDUCT.md).
2. Search existing issues before opening a new one.
3. For a bug, include the affected project/workflow, steps to reproduce, expected result, actual result, and relevant non-sensitive logs.
4. For a larger change, open an issue first so the scope can be discussed.
5. Submit a focused pull request with a clear summary and the checks you actually ran.

Contributions are reviewed for relevance, clarity, licensing, security, and evidence. A suggestion or pull request is not automatically accepted or merged.

### Keep contributions safe

- Never include passwords, API keys, access tokens, private webhook URLs, personal records, or confidential information.
- Use synthetic or public test data when sharing examples.
- Preserve original authorship, copyright notices, licences, and source attribution.
- Do not describe a project or workflow as production-ready unless that status is supported by documented evidence.

For security-sensitive reports, follow the private reporting instructions in the [Security Policy](./SECURITY.md) instead of posting sensitive details publicly.

## ⭐ Star & Support This Collection

If you find this collection useful, your support helps it reach more learners and developers.

<p align="center">
  <a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab">
    <img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&logoColor=white&label=Star%20this%20repository&color=limegreen" alt="Star this AI Engineering Collection repository">
  </a>
  &nbsp;
  <a href="https://github.com/Farhanillahiclass">
    <img src="https://img.shields.io/badge/Follow-Farhan-181717?style=for-the-badge&logo=github" alt="Follow Farhan on GitHub">
  </a>
</p>

**A few ways to support the work:**

- ⭐ **Give this repository a star** if you find the projects, workflows, or documentation helpful.
- 👤 **Follow me on GitHub** to keep up with future updates.
- 🔁 **Share this collection** with someone learning Python, AI, machine learning, or workflow automation.
- 💡 **Suggest an improvement** by opening an issue with clear details.
- 🤝 **Contribute** documentation fixes, reproducible bug reports, or useful improvements through a pull request.

Every star, thoughtful suggestion, and contribution is appreciated. Thank you for supporting independent learning and open-source work.

## Connect

[GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/) · [YouTube](https://www.youtube.com/@LetsAutomateThat_n8n) · [Kaggle](https://www.kaggle.com/muhammadfarhanmrs)

---

<p align="center"><sub>Maintained by Muhammad Farhan · Explore · Understand · Verify · Reuse Responsibly</sub></p>
