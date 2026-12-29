<p align="center"><a href="./education-opportunities-alert-bot.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Education Opportunities Alert Bot project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Education Opportunities Alert Bot isometric project banner" width="100%"></p>

# 🎓 Edu Opportunities Alert Bot

<p align="center"><a href="https://github.com/Farhanillahiclass/edu-opportunities-alert-bot/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/edu-opportunities-alert-bot?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Feedparser-25364a?style=for-the-badge&logo=feedparser&logoColor=white" alt="Feedparser"> <img src="https://img.shields.io/badge/PyWhatKit-25364a?style=for-the-badge&logo=python&logoColor=white" alt="PyWhatKit"> <img src="https://img.shields.io/badge/RSS-25364a?style=for-the-badge&logo=rss&logoColor=white" alt="RSS"></p>

Ek Python automation bot jo **scholarships, free online courses, aur
education-related updates** ko real-time multiple sources se fetch karta
hai aur automatically ek **WhatsApp group** mein bhej deta hai — bina
kisi paid API ke.

## ✨ Features
- 🔄 Real-time data — [fullyscholarships.com](https://fullyscholarships.com) RSS feed + Google News
- 🚫 Duplicate-free — jo item pehle bhej chuka hai wo dobara skip
- 📱 WhatsApp group mein automatic delivery (WhatsApp Web ke zariye)
- ⏰ Daily automatic run (Task Scheduler / cron ke saath)
- 🆓 100% free — koi paid API key nahi chahiye

## 📦 Setup

### 1) Repo clone karein
```bash
git clone https://github.com/YOUR_USERNAME/edu-opportunities-alert-bot.git
cd edu-opportunities-alert-bot
```

### 2) Dependencies install karein
```bash
pip install -r requirements.txt
```

### 3) WhatsApp Web login
Apne default browser mein [web.whatsapp.com](https://web.whatsapp.com)
khol kar QR scan karein aur login rakhein.

### 4) Configure the WhatsApp destination

Copy the example configuration:

```bash
cp .env.example .env
```

Set **exactly one** destination in `.env`:

- `WHATSAPP_GROUP_ID` for a group, or
- `WHATSAPP_PHONE_NUMBER` for one contact.

You can also adjust `SEND_AFTER_MINUTES` and `MAX_ITEMS_PER_DAY`. The bot loads this local file with python-dotenv. Never commit your real `.env` file; it is ignored by Git.

### 5) Test run karein
```bash
python bot.py
```

## ⏰ Daily Automatic Run

**Windows (Task Scheduler):**
1. Task Scheduler -> Create Basic Task
2. Trigger: Daily, apna time set karein
3. Action: Start a Program -> `python.exe` ka path
4. Arguments: `C:\path\to\bot.py`

**Mac/Linux (cron):**
```bash
crontab -e
# roz subah 9 baje chalane ke liye:
0 9 * * * /usr/bin/python3 /full/path/to/bot.py
```

## 🛠️ Customize Sources
`bot.py` ke CONFIG section mein:
- `RSS_SOURCES` — koi bhi website ka `/feed/` URL add kar sakte hain
- `GOOGLE_NEWS_QUERIES` — jo bhi keywords chahiye search karne ke liye

## ⚠️ Notes
- Yeh unofficial automation hai (`pywhatkit` WhatsApp Web browser automation
  use karta hai), isliye laptop/PC us waqt ON aur WhatsApp Web session
  valid hona chahiye.
- `sent_history.json` file delete na karein — isi se duplicate items
  track hote hain.

## 👤 Author
**Muhammad Farhan**
[LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/)

## 📄 License
MIT


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Education Opportunities Alert Bot architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Education Opportunities Alert Bot modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Feedparser-25364a?style=for-the-badge&logo=feedparser&logoColor=white" alt="Feedparser"> <img src="https://img.shields.io/badge/PyWhatKit-25364a?style=for-the-badge&logo=python&logoColor=white" alt="PyWhatKit"> <img src="https://img.shields.io/badge/RSS-25364a?style=for-the-badge&logo=rss&logoColor=white" alt="RSS">

Technology badges reflect the project documentation and declared dependencies.


## Repository structure (verified)

```text
edu-opportunities-alert-bot/
├── bot.py              # Feed collection, filtering and message delivery
├── requirements.txt    # feedparser and pywhatkit
├── LICENSE
└── .gitignore
```


## ⭐ Support this project

If this project is useful, please [star this repository](https://github.com/Farhanillahiclass/edu-opportunities-alert-bot/stargazers), share it with other developers, or open an issue with suggestions.

## 👋 Follow & connect

- [GitHub profile](https://github.com/Farhanillahiclass) · [Follow on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [Issues and feedback](https://github.com/Farhanillahiclass/edu-opportunities-alert-bot/issues)


- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)

## Privacy & configuration

- Destination identifiers and delivery settings are read from local environment configuration, not hard-coded into the source.
- Keep `.env` private and use `.env.example` only as a placeholder template.
- This project automates WhatsApp Web through PyWhatKit; it is not an official WhatsApp Business API integration.
