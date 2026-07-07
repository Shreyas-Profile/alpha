# Personal Assistant Agent

A general-purpose personal assistant that automates monotonous daily tasks — with **a human always in the loop**.

The agent *drafts and proposes* actions. It never sends, posts, or publishes anything on its own. Every action is reviewed and approved from Telegram before it happens.

## Why this project

I wanted to build an assistant I'd actually trust to touch my inbox, my GitHub, and my LinkedIn drafts. That means the interesting engineering isn't just "get the LLM to do the thing" — it's designing the safety rails: a clean approval channel (Telegram), separating *draft* from *send*, and a plugin system so new skills slot in without touching the core loop.

## Architecture (target)

```
┌──────────────┐      ┌──────────────────┐      ┌──────────────┐
│   Scheduler  │─────▶│   Agent loop     │◀────▶│   Skills     │
│  (APScheduler│      │  (Anthropic LLM  │      │  (plugins)   │
│   + cron)    │      │   as the brain)  │      │              │
└──────────────┘      └────────┬─────────┘      └──────────────┘
                               │
                        ┌──────▼───────┐
                        │  Telegram    │  ← me: approve / reject
                        │   (HITL)     │
                        └──────────────┘
                               │
                        ┌──────▼───────┐
                        │   SQLite     │  (state, drafts, history)
                        └──────────────┘
```

**Skills planned:**
- Outlook triage (Microsoft Graph) — summarise inbox, draft replies
- Opportunity finder — official RSS feeds only, no scraping
- LinkedIn draft writer (draft-only; no personal posting API exists)
- GitHub actions (via PAT)
- PDF / image reading
- Later: expose skills via MCP

## Current milestone

**M1 — Telegram echo bot.** Prove the control channel works before anything else.

## Setup

```powershell
# Clone or open this folder
cd personal-assistant

# Create a virtual environment
python -m venv venv
venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Configure your Telegram bot token
Copy-Item .env.example .env
# Edit .env and paste in the token from @BotFather

# Run the echo bot
python echo_bot.py
```

## Stack

Python 3.14, [python-telegram-bot](https://python-telegram-bot.org/), Anthropic API, Microsoft Graph, APScheduler, SQLite.

## Status

Milestone 1 in progress.
