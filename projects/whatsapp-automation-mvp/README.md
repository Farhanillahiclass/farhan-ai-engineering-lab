<p align="center"><a href="./whatsapp-automation-mvp.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download WhatsApp Automation MVP project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="WhatsApp Automation MVP isometric project banner" width="100%"></p>

# WhatsApp Automation MVP

<p align="center"><a href="https://github.com/Farhanillahiclass/chatbot/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/chatbot?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Flask-25364a?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"> <img src="https://img.shields.io/badge/SQLAlchemy-25364a?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy"> <img src="https://img.shields.io/badge/WhatsApp-Cloud-API-25364a?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp Cloud API"> <img src="https://img.shields.io/badge/Streamlit-25364a?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"> <img src="https://img.shields.io/badge/OpenAI-SDK-25364a?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI SDK"> <img src="https://img.shields.io/badge/Requests-25364a?style=for-the-badge&logo=requests&logoColor=white" alt="Requests"></p>

A simple web application that auto-replies to incoming WhatsApp messages based on keyword rules, powered by the **official WhatsApp Cloud API**.

Built with **Python / Flask** and plain HTML.

---

## Features

- **User Authentication** — Register and log in with username / password.
- **Keyword Rules Dashboard** — Create rules like *"If the incoming message is `hello`, reply with `Hi! How can I help?`"*.
- **Webhook Handler** — A secure `/webhook` endpoint that receives messages from Meta, looks up matching keywords, and sends the auto-reply via the WhatsApp Cloud API.

---

## Quick Start

### 1. Prerequisites

| Requirement | Notes |
|---|---|
| Python 3.10+ | Any recent version works |
| Meta Developer Account | [developers.facebook.com](https://developers.facebook.com/) |
| WhatsApp Business App | Create one inside Meta Developer Portal and note your **Phone Number ID** and **Access Token** |

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

| Variable | Description |
|---|---|
| `SECRET_KEY` | Flask session secret (any random string) |
| `WHATSAPP_PHONE_NUMBER_ID` | From Meta Developer Portal → WhatsApp → API Setup |
| `WHATSAPP_ACCESS_TOKEN` | Permanent or temporary token from the same page |
| `WHATSAPP_VERIFY_TOKEN` | Any string you choose — must match the one you enter in Meta's webhook config |

### 4. Run the App

```bash
python run.py
```

The app starts at **http://localhost:5000**.

### 5. Expose Your Webhook (Development)

Meta needs a public HTTPS URL. Use [ngrok](https://ngrok.com/) or a similar tunnel:

```bash
ngrok http 5000
```

Then configure the webhook in Meta Developer Portal:

- **Callback URL:** `https://<your-ngrok-url>/webhook`
- **Verify Token:** the value you set for `WHATSAPP_VERIFY_TOKEN`
- **Subscribe** to the `messages` field.

---

## Project Structure

```
whatsapp_app/
├── __init__.py        # App factory
├── config.py          # Configuration (env vars)
├── models.py          # SQLAlchemy models (User, KeywordRule)
├── auth.py            # Login / Register / Logout
├── dashboard.py       # Keyword rule CRUD
├── webhook.py         # Meta webhook verification & message handler
└── templates/
    ├── base.html       # Shared layout
    ├── login.html
    ├── register.html
    └── dashboard.html
run.py                 # Entry point
.env.example           # Sample env file
```

---

## Legacy Chatbot

The original Streamlit chatbot is still available:

```bash
streamlit run streamlit_app.py
```

---

## License

Apache 2.0 — see [LICENSE](LICENSE).


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="WhatsApp Automation MVP architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="WhatsApp Automation MVP modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Flask-25364a?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"> <img src="https://img.shields.io/badge/SQLAlchemy-25364a?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy"> <img src="https://img.shields.io/badge/WhatsApp-Cloud-API-25364a?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp Cloud API"> <img src="https://img.shields.io/badge/Streamlit-25364a?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"> <img src="https://img.shields.io/badge/OpenAI-SDK-25364a?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI SDK"> <img src="https://img.shields.io/badge/Requests-25364a?style=for-the-badge&logo=requests&logoColor=white" alt="Requests">

Technology badges reflect the project documentation and declared dependencies.


## Repository structure (verified)

```text
chatbot/
├── whatsapp_app/       # Flask app factory, auth, dashboard, models, webhook
│   └── templates/      # Login, registration and dashboard pages
├── wiki/               # Architecture, setup, deployment and usage guides
├── .env.example
├── run.py              # Flask entry point
├── streamlit_app.py    # Legacy Streamlit interface
├── requirements.txt
├── LICENSE
└── README.md
```



## ⭐ Support this project

If this project is useful, please [star this repository](https://github.com/Farhanillahiclass/chatbot/stargazers), share it with other developers, or open an issue with suggestions.

## 👋 Follow & connect

- [GitHub profile](https://github.com/Farhanillahiclass) · [Follow on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [Issues and feedback](https://github.com/Farhanillahiclass/chatbot/issues)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
