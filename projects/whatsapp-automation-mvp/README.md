<p align="center"><a href="./whatsapp-automation-mvp.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download WhatsApp Automation MVP project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="WhatsApp Automation MVP isometric project banner" width="100%"></p>

# WhatsApp Automation MVP

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-22C55E?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Flask-22C55E?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"> <img src="https://img.shields.io/badge/SQLAlchemy-22C55E?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy"> <img src="https://img.shields.io/badge/WhatsApp-Cloud-API-22C55E?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp Cloud API"> <img src="https://img.shields.io/badge/Streamlit-22C55E?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"> <img src="https://img.shields.io/badge/OpenAI-SDK-22C55E?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI SDK"> <img src="https://img.shields.io/badge/Requests-22C55E?style=for-the-badge&logo=requests&logoColor=white" alt="Requests"></p>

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




## Application architecture and message lifecycle

The primary application is a Flask web app. The app factory initializes configuration and extensions; authentication routes manage user sessions; SQLAlchemy models represent users and keyword rules; the dashboard provides keyword-rule CRUD; and the webhook handler receives WhatsApp Cloud API events and sends matching replies.

| Component | Responsibility |
|---|---|
| App factory/config | Flask setup and environment-based settings |
| Authentication | Register, log in and log out |
| Data models | User and keyword-rule records |
| Dashboard | Create, view, update and delete reply rules |
| Webhook | Meta verification and incoming message handling |
| Cloud API integration | Send the configured auto-reply |
| Legacy interface | Separate Streamlit chatbot entry point |

### Configuration and security review

Set a strong unique Flask SECRET_KEY and keep the WhatsApp access token and webhook verify token in a local environment file. The current config.py includes insecure fallback values (change-me-in-production and my-verify-token); override both before running outside a disposable local test. Configure the Meta callback URL and subscribed message event.

**Source review finding:** the GET verification route checks the configured verify token, but the POST message handler does not verify Meta's X-Hub-Signature-256 request signature. Do not expose the current webhook publicly as-is. Add signature verification using the app secret, validate payload structure, and use HTTPS. Also review CSRF protection for dashboard forms, login rate limiting, session-cookie settings, rate limits on replies and logging of upstream response bodies. Restrict dashboard access and avoid logging message bodies or tokens unnecessarily.

### Operational limitations

The local development tunnel is temporary and is not a production deployment. A valid Meta Business/Cloud API configuration, approved message templates where required, account permissions and platform policy compliance may be needed for outbound messaging. Test using a dedicated test number and synthetic messages. The legacy Streamlit app is a separate interface and should not be confused with the Flask webhook/dashboard path.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)