import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown",
        "disable_web_page_preview": False
    }
    try:
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        return True
    except Exception as e:
        print(f"[Telegram] Error: {e}")
        return False

def format_job_message(title, company, location, source, link, salary=""):
    msg = f"*New Job Alert!*\n\n"
    msg += f"*{title}*\n"
    msg += f"Company: {company}\n"
    msg += f"Location: {location}\n"
    msg += f"Source: {source}\n"
    if salary:
        msg += f"Salary: {salary}\n"
    msg += f"\n[View Job]({link})"
    return msg
