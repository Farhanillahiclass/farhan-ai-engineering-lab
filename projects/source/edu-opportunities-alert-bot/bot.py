"""
EDU OPPORTUNITIES ALERT BOT
============================
Scholarships, free courses aur education-related updates ko multiple
sources se real-time fetch karke ek WhatsApp GROUP mein automatically
bhejta hai. Duplicate items dobara nahi bhejta.

SOURCES (isay aap CONFIG mein badal/add kar sakte hain):
  1) fullyscholarships.com  -> RSS feed (scholarships, free courses,
     internships, fellowships waghera)
  2) Google News            -> "free AI course", "scholarship" waghera
     ke live search results

SETUP (sirf ek dafa):
    pip install -r requirements.txt

Aur apne browser mein web.whatsapp.com login rakhein.
"""

import datetime
import json
import os
import re
import feedparser
import pywhatkit as kit

# ---------------------- CONFIG (apne hisaab se change karein) ----------------------

# WhatsApp GROUP ka ID. Group ke invite link se nikalta hai:
#   Invite link: https://chat.whatsapp.com/AbCdEfGhIjKlMnOp
#   GROUP_ID yahan hoga: "AbCdEfGhIjKlMnOp"  (link ka aakhri part)
GROUP_ID = "IHRUWJbSVQDBbSGiAKn6oN"

# Agar single contact ko bhejna ho GROUP ki jagah, to yeh set karein
# aur GROUP_ID = None kar dein
PHONE_NUMBER = None   # e.g. "+92XXXXXXXXXX"

SEND_AFTER_MINUTES = 2      # abhi se kitni der baad message bhejna hai
MAX_ITEMS_PER_DAY = 6       # roz max kitne naye items bhejne hain

# RSS feeds jo fetch karne hain (WordPress sites ka /feed/ standard hota hai)
RSS_SOURCES = [
    "https://fullyscholarships.com/feed/",
]

# Google News search queries (RSS ki tarah hi kaam karta hai)
GOOGLE_NEWS_QUERIES = [
    "free AI course certificate",
    "fully funded scholarship apply deadline",
]

HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sent_history.json")
# -------------------------------------------------------------------------------------


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return set(json.load(f))
    return set()


def save_history(sent_links):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(list(sent_links), f, indent=2)


def clean_html(raw_html):
    text = re.sub("<[^<]+?>", "", raw_html or "")
    return text.strip()[:220]


def fetch_from_rss(url):
    items = []
    feed = feedparser.parse(url)
    for entry in feed.entries:
        items.append({
            "title": entry.title,
            "link": entry.link,
            "published": entry.get("published", "Recent"),
            "details": clean_html(entry.get("summary", "")) or "Details ke liye link dekhein",
        })
    return items


def fetch_from_google_news(query):
    url = f"https://news.google.com/rss/search?q={query.replace(' ', '+')}&hl=en-US&gl=US&ceid=US:en"
    return fetch_from_rss(url)


def fetch_all_items():
    all_items = []
    seen_links = set()

    for rss_url in RSS_SOURCES:
        for item in fetch_from_rss(rss_url):
            if item["link"] not in seen_links:
                seen_links.add(item["link"])
                all_items.append(item)

    for query in GOOGLE_NEWS_QUERIES:
        for item in fetch_from_google_news(query):
            if item["link"] not in seen_links:
                seen_links.add(item["link"])
                all_items.append(item)

    return all_items


def build_message(new_items):
    today = datetime.date.today().strftime("%d-%b-%Y")
    lines = [f"🎓 *Scholarships & Free Courses Update* ({today})", ""]

    for i, item in enumerate(new_items, start=1):
        lines.append(f"{i}. *{item['title']}*")
        lines.append(f"   🔗 {item['link']}")
        lines.append(f"   🗓️ {item['published']}")
        lines.append(f"   ℹ️ {item['details']}")
        lines.append("")

    lines.append("_Automatically fetched & sent via Python bot_")
    return "\n".join(lines)


def send_message(message):
    now = datetime.datetime.now()
    send_time = now + datetime.timedelta(minutes=SEND_AFTER_MINUTES)
    hour, minute = send_time.hour, send_time.minute

    if GROUP_ID:
        kit.sendwhatmsg_to_group(GROUP_ID, message, hour, minute, wait_time=20)
    else:
        kit.sendwhatmsg(PHONE_NUMBER, message, hour, minute, wait_time=20)

    print(f"✅ Message {hour:02d}:{minute:02d} baje bhejne ke liye schedule ho gaya.")


if __name__ == "__main__":
    print("🔍 Scholarships / free courses / education alerts dhoond raha hoon...")
    all_items = fetch_all_items()
    sent_links = load_history()

    new_items = [it for it in all_items if it["link"] not in sent_links][:MAX_ITEMS_PER_DAY]

    if not new_items:
        print("ℹ️ Aaj koi naya item nahi mila. Message skip kar diya.")
    else:
        msg = build_message(new_items)
        print("---- Message Preview ----")
        print(msg)
        print("--------------------------")
        send_message(msg)

        for it in new_items:
            sent_links.add(it["link"])
        save_history(sent_links)
        print(f"📝 {len(new_items)} naye items history mein save ho gaye.")
