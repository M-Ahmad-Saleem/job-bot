# Job Search Bot v2 — LinkedIn + RSS
## Monitors: LinkedIn (Remote/UAE/US/Lahore/Karachi) + Indeed + Rozee.pk + Remote OK

---

## SETUP GUIDE

### Step 1 — Telegram Bot (2 min)
1. @BotFather open karo → /newbot → naam do → TOKEN copy karo
2. @userinfobot open karo → CHAT_ID copy karo

### Step 2 — GitHub Repo Banao
1. github.com par naya private repo banao
2. Yeh saari files upload karo

### Step 3 — Secrets Add Karo
GitHub repo → Settings → Secrets and variables → Actions → New repository secret

Yeh 4 secrets daalo:

| Secret Name        | Value                  |
|--------------------|------------------------|
| TELEGRAM_BOT_TOKEN | BotFather wala token   |
| TELEGRAM_CHAT_ID   | Tumhara chat ID        |
| LINKEDIN_EMAIL     | LinkedIn email         |
| LINKEDIN_PASSWORD  | LinkedIn password      |

### Step 4 — Actions Enable Karo
Repo → Actions tab → "I understand my workflows" → Enable

Done! Har 2 ghante mein automatically chalega.

---

## LOCAL RUN (testing ke liye)
pip install -r requirements.txt
playwright install chromium

# config.py mein credentials fill karo, phir:
python main.py --once

---

## TELEGRAM NOTIFICATION FORMAT
New Job Alert!

Senior UI/UX Designer
Company: Acme Corp
Location: Remote
Source: LinkedIn

[View Job] → link

---

## FILES
- config.py          — sari settings (keywords, locations, credentials)
- main.py            — entry point
- linkedin_scraper.py — Playwright based LinkedIn scraper
- rss_scraper.py     — Indeed, Rozee, Remote OK RSS feeds
- notifier.py        — Telegram notifications
- seen_jobs.py       — duplicate prevention
- requirements.txt   — Python packages
- .github/workflows/ — GitHub Actions config

---

## KEYWORDS UPDATE KARO
config.py mein CV_KEYWORDS list update karo apni skills ke mutabiq.

## LOCATIONS UPDATE KARO
config.py mein LINKEDIN_SEARCHES list mein location add/remove karo.
