# WhatsApp Automation MVP

A Flask-based web application that lets a user manage keyword/reply rules and receive incoming WhatsApp Cloud API webhook events. The current webhook handler checks incoming text messages against configured keyword rules and sends a matching reply through Meta's Cloud API.

> **Integration status:** this package requires valid Meta configuration, credentials, and a publicly reachable HTTPS webhook callback. The source review does not establish a successful live Meta integration. Review the security limitations below before exposing the app.

## Main features

- User registration and login.
- Dashboard for creating and managing keyword/reply rules.
- Flask webhook verification endpoint at `/webhook`.
- Text-message handling for incoming webhook events.
- Exact keyword matching after trimming and lowercasing the incoming text.
- Outbound replies through the WhatsApp Cloud API.

## Requirements

- Python 3.10+ as stated in the source documentation.
- Meta Developer account and WhatsApp Cloud API configuration for live integration.
- Public HTTPS callback URL for Meta webhook delivery.
- Valid phone-number ID, access token, and webhook verify token.

## Install

Extract the archive and open a terminal in the project folder.

Create and activate a virtual environment:

```bash
python -m venv .venv
```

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

## Configure environment variables

Copy `.env.example` to `.env` and replace the placeholders with your own values:

```env
SECRET_KEY=replace-with-a-long-random-secret
WHATSAPP_PHONE_NUMBER_ID=your-phone-number-id
WHATSAPP_ACCESS_TOKEN=your-access-token
WHATSAPP_VERIFY_TOKEN=choose-a-private-verification-token
```

Keep `.env` private. Do not commit real tokens or secrets.

The current configuration contains fallback values such as `change-me-in-production` and `my-verify-token`. Override these values before running the application beyond a disposable local test.

## Run the Flask application

```bash
python run.py
```

The development server is configured on port `5000`. Open:

```text
http://localhost:5000
```

The current `run.py` uses Flask debug mode and binds to `0.0.0.0`. Treat this as development configuration only. Do not expose the debug server to the public internet.

## Configure a development webhook

Meta needs a publicly reachable HTTPS callback. For local development, a tunnelling tool can expose port 5000:

```bash
ngrok http 5000
```

In the Meta Developer Portal, configure:

- **Callback URL:** `https://<your-ngrok-url>/webhook`
- **Verify token:** the exact value configured as `WHATSAPP_VERIFY_TOKEN`
- **Webhook field:** subscribe to `messages`

Replace `<your-ngrok-url>` with the HTTPS hostname assigned by your tunnel. It is a placeholder, not a working URL.

## Message handling behaviour

The webhook source currently:

- Handles text messages.
- Normalizes the incoming message by trimming whitespace and converting it to lowercase.
- Uses exact keyword equality against the configured rule.
- Sends a matching reply through the WhatsApp Cloud API endpoint.
- Does not describe a general natural-language intent engine or AI response system.

The separate `streamlit_app.py` is a legacy Streamlit/OpenAI chatbot interface. It is not the Flask WhatsApp webhook application.

## Security review — required before public deployment

The inspected webhook source verifies the GET challenge using `WHATSAPP_VERIFY_TOKEN`, but the POST handler does not verify Meta's `X-Hub-Signature-256` request signature. Do not describe the current webhook as fully secure or expose it publicly as-is. Add signature verification using the Meta app secret and validate incoming payloads before processing them.

Also review:

- Replace default Flask secret and verify-token values.
- Disable debug mode outside local development.
- Use HTTPS.
- Configure secure session-cookie settings and appropriate CSRF protection for dashboard forms.
- Add authentication protections such as rate limiting.
- Avoid logging access tokens or unnecessary message content.
- Review outbound-message rate limits and Meta's messaging policies.

## Project files

| File | Purpose |
|---|---|
| `run.py` | Flask development entry point |
| `whatsapp_app/` | Flask app factory, authentication, dashboard, models, and webhook |
| `streamlit_app.py` | Separate legacy Streamlit interface |
| `.env.example` | Example environment configuration |
| `requirements.txt` | Python dependencies |
| `LICENSE` | License text |

## License

See the included `LICENSE` file.
