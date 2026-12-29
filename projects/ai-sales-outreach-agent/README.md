<p align="center"><a href="./ai-sales-outreach-agent.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download AI Sales Outreach Agent project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Autonomous AI Sales Outreach &amp; Lead Qualification Agent isometric project banner" width="100%"></p>

# 🤖 Autonomous AI Sales Outreach & Lead Qualification Agent

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Make.com-0EA5A4?style=for-the-badge&logo=make&logoColor=white" alt="Make.com"> <img src="https://img.shields.io/badge/Gmail-0EA5A4?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"> <img src="https://img.shields.io/badge/AI-Agent-0EA5A4?style=for-the-badge&logo=openai&logoColor=white" alt="AI Agent"> <img src="https://img.shields.io/badge/Slack-0EA5A4?style=for-the-badge&logo=slack&logoColor=white" alt="Slack"> <img src="https://img.shields.io/badge/JSON-0EA5A4?style=for-the-badge&logo=json&logoColor=white" alt="JSON"></p>

This project documents an applied automation implementation, including its workflow design, integrations and operational considerations.

This repository documents a Make.com sales-support workflow that automates inbound lead processing, company research, lead qualification and follow-up draft preparation. The workflow places tailored email drafts in Gmail for a person to review before sending; it is therefore human-reviewed rather than fully hands-off.

---

## 🔗 Live Automation Links

* **GitHub Repository:** [FarhanIllahiclass / AI-Sales-Outreach-Agent-Make](https://github.com/Farhanillahiclass/AI-Sales-Outreach-Agent-Make/tree/main)
* **Deployable Make.com Template:** [Clone My Sales Outreach Agent Template Here](https://eu1.make.com/public/shared-scenario/Yc4hBGX2pB4/sales-outreach-agent)

---

## 🚀 Key Features

* 📩 **Automated Lead Ingestion:** Instantly triggers whenever a new unread sales inquiry hits your Gmail inbox.
* 🔍 **Autonomous Web Research:** Extracts the sender's company domain and triggers a Make AI Web Search to pull real-time intelligence (company size, sector, pain points).
* 📊 **Smart Qualification Framework:** Analyzes the data to score leads as **HIGH, MEDIUM, or LOW** priority based on budget and intent signals.
* 📅 **Google Calendar Integration:** Dynamically fetches availability for the next 7 days and inserts 2-3 specific meeting time proposals into the response for high-value leads.
* ✍️ **Ghostwritten HTML Drafts:** Writes a tailored response using professional inline-styled HTML and drops it right into your Gmail Drafts folder for a final review.
* 💬 **Slack Team Sync:** Sends an instant notification to your team's Slack channel as soon as a lead is successfully processed.

---

## 🛠️ System Architecture & Tech Stack

* **Platform:** Make.com (Advanced No-Code Infrastructure)
* **AI Architecture:** Native Make AI Agent Protocol (GPT-4o / GPT-4-turbo backend)
* **Integrations:** Gmail API, Google Calendar API, Slack API, and Make AI Web Search.

---

## 📦 Deployment Guide

1. Click my **[Shared Template Link](https://eu1.make.com/public/shared-scenario/Yc4hBGX2pB4/sales-outreach-agent)** to clone the blueprint into your Make.com workspace.
2. Fix the **5 core connections** that reset during cloning for security:
    * **Gmail Modules:** Connect your active workspace or business email.
    * **Make AI Agent Module:** Authorize your AI provider, choose your model, and re-map the input fields if prompted.
    * **Google Calendar & Slack Modules:** Authenticate your respective team workspaces.
3. Enable the scenario only after reviewing the configuration, permissions and test results in your own workspace.

---

## 💼 Connect With Me
If you are a business owner, agency founder, or consultant looking to deploy custom AI automations like this to save hundreds of hours, feel free to reach out to me! I design end-to-end bespoke solutions tailored to your unique business operations.

---

## 📄 License
This project is open-source and available under the **MIT License**. See the `LICENSE` file for more details.


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Autonomous AI Sales Outreach &amp; Lead Qualification Agent architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Autonomous AI Sales Outreach &amp; Lead Qualification Agent project modules" width="100%"></p>


## Repository structure (collection package)

```text
ai-sales-outreach-agent/
├── README.md
├── README_LAUNCHER.md
├── POLICIES.md
├── OPEN_BLUEPRINT.bat
├── ai-sales-outreach-agent.zip
├── portfolio-visuals/
│   ├── hero.svg
│   ├── architecture.svg
│   └── project-cards.svg
└── card.svg
```

The downloadable ZIP contains the packaged project files. The separate source repository is linked above; this folder is the collection's documentation and package entry.



## Technical scope and operating model

This package is a Make.com scenario blueprint, not a native Python application. Its documented flow starts from unread Gmail inquiries, extracts sender/company context, uses Make AI web research and an AI agent to prepare qualification information, checks Google Calendar availability for proposed meeting windows, creates a tailored Gmail draft, and sends a Slack notification. The human operator reviews the draft before sending.

| Area | Detail |
|---|---|
| Platform | Make.com |
| Inputs | New unread Gmail inquiry and sender/company information |
| Research | Company-domain research through Make AI web search |
| Qualification | High / medium / low priority based on budget and intent signals |
| Scheduling support | Google Calendar availability lookup for the next 7 days |
| Output | Gmail draft, Slack notification and proposed meeting slots |
| Human control | Email remains a draft for manual review and send |

### Setup and validation boundaries

The shared Make template must be cloned into your own account and all connections re-authorized. Review the permissions granted to Gmail, Calendar and Slack, and inspect the AI prompt, qualification criteria and generated HTML before enabling the scenario. Test with synthetic inquiry messages and a test calendar. The public repository package is a presentation/export wrapper around the linked Make scenario; do not assume its ZIP contains the live scenario definition or current account configuration.

### Known limitations

Research quality depends on the availability and accuracy of public company information. AI-generated qualification and email copy can be wrong or biased. Calendar suggestions may become stale before a person responds. Human review is required before any external email is sent. The scenario is not a substitute for consent, suppression, privacy and email-compliance controls.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)