import os

# =============================================
# APNI SETTINGS YAHAN FILL KARO
# =============================================

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8957143376:AAEYCjiPh1-MPtXozLFAe4qZMf14iSEPXPQ")
TELEGRAM_CHAT_ID   = os.environ.get("TELEGRAM_CHAT_ID",   "8950125724")

# LinkedIn credentials (GitHub Secrets mein daalo)
LINKEDIN_EMAIL    = os.environ.get("LINKEDIN_EMAIL",    "your@email.com")
LINKEDIN_PASSWORD = os.environ.get("LINKEDIN_PASSWORD", "yourpassword")

SEEN_JOBS_FILE = "seen_jobs.json"

# CV Keywords - apne hisaab se update karo
CV_KEYWORDS = [
    "ui/ux", "ui ux", "product designer", "ux designer", "ui designer",
    "figma", "design system", "user experience", "interaction design",
    "senior designer", "lead designer", "product design"
]

# LinkedIn search queries - multiple locations
LINKEDIN_SEARCHES = [
    {"keywords": "UI UX Designer", "location": "Remote",         "f_WT": "2"},
    {"keywords": "UI UX Designer", "location": "Dubai",          "f_WT": ""},
    {"keywords": "UI UX Designer", "location": "United Arab Emirates", "f_WT": ""},
    {"keywords": "UI UX Designer", "location": "United States",  "f_WT": "2"},
    {"keywords": "Product Designer","location": "Remote",        "f_WT": "2"},
    {"keywords": "UI UX Designer", "location": "Lahore",         "f_WT": ""},
    {"keywords": "UI UX Designer", "location": "Karachi",        "f_WT": ""},
]

# RSS Feeds
RSS_FEEDS = [
    "https://rss.indeed.com/rss?q=UI+UX+Designer&l=Remote&sort=date",
    "https://weworkremotely.com/remote-jobs/search.rss?term=ux+designer",
    "https://remoteok.com/remote-ux-designer-jobs.rss",
    "https://www.rozee.pk/rss/jobs?q=ui+ux+designer",
]
