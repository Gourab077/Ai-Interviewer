# AI Interviewer

A Streamlit application for resume-aware, Groq-powered mock interviews.

## Features

- Candidate name and target-role validation
- PDF resume upload and text extraction
- Groq resume analysis
- Text interview with 6 configurable questions
- Structured practice scoring and feedback
- Local email/password accounts with salted password hashes
- One-click demo access without account creation
- Optional Beyond Presence avatar preparation with a graceful text fallback
- Session clearing and privacy controls

## Setup

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add `GROQ_API_KEY` to `.env`. Run the landing page and dashboard navigation:

```powershell
streamlit run main.py
```

The landing page opens first. Create an account or log in to access the dashboard; “Try Demo” opens a fresh interview session without an account. The app provides local demonstration fallbacks when no Groq API key is configured.

Accounts are stored in `.data/accounts.sqlite3` on this app instance, which is excluded from Git. Passwords are stored as salted PBKDF2-HMAC-SHA256 hashes, never as plaintext. This prototype does not include email verification, password recovery, or cross-instance account synchronization; use a managed identity provider before exposing a public production service.

## Beyond Presence

The exact Beyond Presence SDK and response-capture workflow must be confirmed from the provider account. Set `BEYOND_PRESENCE_API_KEY` and `BEYOND_PRESENCE_AGENT_ID` when available. Until then, avatar mode is clearly marked unavailable and candidates can switch to text mode.

## Tests

```powershell
py -m pytest -q
```

