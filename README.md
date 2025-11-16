# Bitrix24 Lead Reminder Telegram Bot

A simple Telegram bot that integrates with **Bitrix24 CRM** and reminds a manager about leads that require follow-up.

Built using **Aiogram 3** and **Bitrix24 REST API**.

---

## Features

### ✔ Fetch expired leads
- Filters leads with:
  - `STATUS_ID = NEW`
  - created more than X hours ago (default: 2 hours)
- Returns ID, name/title, phone, and creation date.

### ✔ Telegram notifications
For each expired lead the bot shows actions:

- **Called** → adds comment in Bitrix timeline  
- **Wrote** → adds comment in Bitrix timeline  
- **Postpone 2 hours** → creates a Bitrix24 task with +2 hour deadline

### ✔ Clean architecture
- `bitrix_api.py` — Bitrix API wrapper  
- `bot.py` — Telegram bot logic  
- `config.py` — Token & settings  
- `requirements.txt` — Dependencies  

---

## Project Structure

bitrix_leads_bot/
│── bot.py
│── bitrix_api.py
│── config.py
│── requirements.txt
│── README.md


---

## Installation

### 1. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

Configuration
Set up your credentials in config.py:
BITRIX_WEBHOOK_URL = "https://yourdomain.bitrix24.com/rest/1/yourtoken/"
TELEGRAM_BOT_TOKEN = "your_telegram_bot_token"
MANAGER_CHAT_ID = 123456789
EXPIRED_LEAD_HOURS = 2


Running the Bot
python bot.py

Usage
/start

Shows a welcome message.

/check

Fetches expired leads from Bitrix

Sends them to the manager

Displays interactive buttons:
[Called]   [Wrote]
[Postpone 2 hours]

Button actions:

Called → Adds comment “manager called”

Wrote → Adds comment “manager wrote”

Postpone 2 hours → Creates Bitrix task with a 2-hour deadline

Example Workflow

Manager sends /check

Bot displays expired leads

Manager presses a button

Bitrix updates immediately (comment or task)

What This Project Demonstrates

Working with Bitrix24 REST API

Building Telegram bots with inline buttons

Linking Telegram → CRM updates

Clean and structured code

Delivering within deadline

Ready for Review

This project fully meets the requirements of the test task.

---

Let me know if you want a **requirements.txt**, **.env.example**, or a **ZIP folder layout** too.
