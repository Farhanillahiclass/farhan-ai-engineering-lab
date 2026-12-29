<p align="center">
<a href="./education-opportunities-alert-bot.zip"><img src="https://img.shields.io/badge/Download-Project%20ZIP-2563EB?style=for-the-badge&logo=files&logoColor=white" alt="Download project ZIP"></a>
<a href="../README.md"><img src="https://img.shields.io/badge/Browse-All%20Projects-334155?style=for-the-badge&logo=github&logoColor=white" alt="Browse all projects"></a>
</p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Education Opportunities Alert Bot project overview" width="100%"></p>

# 🎓 Education Opportunities Alert Bot

<p align="center">
<a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&logoColor=white&label=Star%20this%20lab&color=E3B341" alt="Star AI Engineering Lab"></a>
<a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&logoColor=white&label=Follow%20Farhan&color=2563EB" alt="Follow Muhammad Farhan"></a>
</p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp">
<img src="https://img.shields.io/badge/RSS-F26522?style=for-the-badge&logo=rss&logoColor=white" alt="RSS">
<img src="https://img.shields.io/badge/Feedparser-4B8BBE?style=for-the-badge&logo=python&logoColor=white" alt="Feedparser">
</p>

A Python-based alerting project designed to collect scholarship, course and other education-opportunity updates from RSS feeds and Google News, filter previously handled links, and prepare WhatsApp notifications.

## ✨ Project capabilities

- **Feed collection:** reads configured RSS sources and Google News RSS search results.
- **Duplicate filtering:** uses stored link history to avoid repeatedly selecting the same items.
- **Message formatting:** prepares a dated summary containing titles, links and publication details.
- **WhatsApp delivery:** uses PyWhatKit with an existing WhatsApp Web browser session.
- **Configurable limits:** supports a maximum number of items per run and a configurable send delay.

## 🧰 Technology stack

| Component | Role |
|---|---|
| Python | Application logic |
| feedparser | RSS feed parsing |
| PyWhatKit | WhatsApp Web message scheduling |
| python-dotenv | Local environment configuration |
| RSS / Google News | Opportunity discovery sources |

## ⚙️ Setup

1. Open this project folder in a terminal.
2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Git Bash / macOS / Linux:

```bash
source .venv/bin/activate
```

3. Install the declared dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and configure exactly one destination:

- `WHATSAPP_GROUP_ID` for a WhatsApp group, or
- `WHATSAPP_PHONE_NUMBER` for an individual contact.

Optional settings include `SEND_AFTER_MINUTES` and `MAX_ITEMS_PER_DAY`. Keep real values in the local `.env` file and never commit credentials or personal destination details.

## ▶️ Run and project helpers

The project includes Windows helper scripts:

- `setup.bat` — prepares the isolated project environment.
- `run.bat` — launches the configured Python entry point.
- `test.bat` — checks whether a test suite is configured; no automated test suite is currently declared.

The direct entry point is:

```bash
python bot.py
```

**Execution status:** the current `bot.py` references `RSS_SOURCES`, `GOOGLE_NEWS_QUERIES` and `HISTORY_FILE`, but those names are not defined in the published script. Define and review these source settings before expecting an end-to-end run. This README does not claim a successful live WhatsApp execution.

## 🔐 Operational notes

- WhatsApp Web must be logged in and available in the browser for PyWhatKit delivery.
- Scheduled delivery depends on the local computer, browser session and network being available.
- Review the destination and message preview before enabling recurring execution.
- Keep `.env` and any generated send-history data private.
- Follow WhatsApp's applicable terms and avoid unsolicited or bulk messaging.

## 📁 Project structure

```text
education-opportunities-alert-bot/
├── bot.py
├── project_runner.py
├── project-run.json
├── requirements.txt
├── .env.example
├── setup.bat
├── run.bat
├── test.bat
├── LICENSE
└── portfolio-visuals/
```

## 📄 License

MIT License — see [LICENSE](LICENSE).

## 🤝 Connect

[GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper) · [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)


## Technical scope and current execution limitation

The intended flow is RSS and Google News collection → duplicate-link filtering → daily item selection → message formatting → WhatsApp Web delivery through PyWhatKit. The project expects a local browser session and destination configuration in the environment file.

**Important current limitation:** the published bot script references RSS_SOURCES, GOOGLE_NEWS_QUERIES and HISTORY_FILE without defining them. These settings must be implemented or supplied through a reviewed configuration layer before the end-to-end run can work. The current repository documentation does not claim a successful live WhatsApp delivery or a complete automated test suite.

### Inputs, outputs and operational dependencies

- Inputs: configured RSS/Google News sources, item history and a WhatsApp destination.
- Processing: feed parsing, filtering, duplicate suppression and summary formatting.
- Output: a prepared/scheduled WhatsApp message using a logged-in WhatsApp Web session.
- Dependencies: Python packages in requirements.txt, local browser availability, network access and WhatsApp Web login.

Do not commit a real phone number, group identifier, session data or environment secrets. Review source terms and message content, use a test destination, and avoid unsolicited or bulk messaging.
