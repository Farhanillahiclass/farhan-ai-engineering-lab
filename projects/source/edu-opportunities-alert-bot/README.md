# 🎓 Edu Opportunities Alert Bot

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

### 4) WhatsApp Group ID set karein
`bot.py` kholein aur `GROUP_ID` set karein:

Group ka invite link kholein (Group Info -> Invite via Link), jaise:
```
https://chat.whatsapp.com/AbCdEfGhIjKlMnOp
```
Sirf **aakhri part** (`AbCdEfGhIjKlMnOp`) copy karke `bot.py` mein daal dein:
```python
GROUP_ID = "AbCdEfGhIjKlMnOp"
```

> ⚠️ Bot us group ka member zaroor hona chahiye jis number se WhatsApp
> Web login hai.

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
