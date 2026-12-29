# Education Opportunities Alert Bot

A Python project that collects scholarship, course, and other education-opportunity updates from RSS feeds and Google News RSS searches, filters previously handled links, formats a dated summary, and schedules a WhatsApp message through PyWhatKit.

> **Current source limitation:** the published `bot.py` references `RSS_SOURCES`, `GOOGLE_NEWS_QUERIES`, and `HISTORY_FILE`, but these names are not defined in the published script. Review and define these settings before expecting an end-to-end run. This package has not been verified as a working live WhatsApp integration.

## Features

- Reads configured RSS feeds and Google News RSS search results.
- Removes duplicate links within a collection run.
- Uses a history file to avoid selecting previously handled links.
- Formats titles, links, publication details, and short descriptions into a dated message.
- Schedules delivery through PyWhatKit using an existing WhatsApp Web browser session.
- Supports either a WhatsApp group destination or an individual phone number.
- Supports configurable send delay and maximum items per run.

## Technology

- Python
- `feedparser` for RSS parsing
- `pywhatkit` for WhatsApp Web scheduling
- `python-dotenv` for local environment configuration

## Requirements

- Python and pip
- A browser session logged in to WhatsApp Web for PyWhatKit delivery
- Network access to the configured RSS and Google News feeds
- A local `.env` file with a destination configured

## Setup

Open a terminal in the extracted project folder.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Git Bash**
```bash
source .venv/Scripts/activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure one destination:

```env
WHATSAPP_GROUP_ID=
WHATSAPP_PHONE_NUMBER=
SEND_AFTER_MINUTES=2
MAX_ITEMS_PER_DAY=6
```

Set either `WHATSAPP_GROUP_ID` or `WHATSAPP_PHONE_NUMBER`, not both. Keep real destination details in your local `.env` file and do not commit it.

## Configuration review required before running

The current script uses these names without defining them:

- `RSS_SOURCES`
- `GOOGLE_NEWS_QUERIES`
- `HISTORY_FILE`

They must be defined in the application before the feed-collection and history functions can work. The `.env.example` currently does not provide these three settings. Review the feed URLs, search terms, history-file path, destination, and scheduling behavior before attempting a run.

The direct entry point is:

```bash
python bot.py
```

The package includes Windows helper scripts:

- `setup.bat` — environment setup helper
- `run.bat` — run helper
- `test.bat` — test helper; no automated test suite is declared

## Operational notes

- PyWhatKit relies on an active local browser session and the local computer remaining available.
- Review the message preview and destination before scheduling.
- Do not use this project for unsolicited or bulk messaging.
- Keep `.env` and generated send-history data private.
- This README does not claim a successful live WhatsApp execution.

## Main files

| File | Purpose |
|---|---|
| `bot.py` | Feed collection, filtering, formatting, and scheduling logic |
| `.env.example` | Example local configuration |
| `requirements.txt` | Python dependencies |
| `project-run.json` | Project runner metadata |
| `setup.bat` / `run.bat` / `test.bat` | Windows helper scripts |
| `LICENSE` | License text |

## License

See the included `LICENSE` file.
