import time
import hashlib
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
from config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD, LINKEDIN_SEARCHES, CV_KEYWORDS
from notifier import send_telegram, format_job_message
import seen_jobs as sj

LINKEDIN_BASE = "https://www.linkedin.com"

def make_id(title, company, link):
    raw = f"{title}|{company}|{link}"
    return "li_" + hashlib.md5(raw.encode()).hexdigest()[:12]

def is_relevant(title):
    return any(kw in title.lower() for kw in CV_KEYWORDS)

def build_search_url(keywords, location, f_WT=""):
    base = f"{LINKEDIN_BASE}/jobs/search/?keywords={keywords.replace(' ', '+')}&location={location.replace(' ', '+')}&sortBy=DD&f_TPR=r86400"
    if f_WT:
        base += f"&f_WT={f_WT}"
    return base

def login(page):
    print("[LinkedIn] Logging in...")
    page.goto(f"{LINKEDIN_BASE}/login", wait_until="domcontentloaded")
    time.sleep(2)
    page.fill("#username", LINKEDIN_EMAIL)
    page.fill("#password", LINKEDIN_PASSWORD)
    page.click("button[type='submit']")
    page.wait_for_url("**/feed/**", timeout=20000)
    print("[LinkedIn] Logged in successfully")
    time.sleep(3)

def scrape_search(page, keywords, location, f_WT=""):
    url = build_search_url(keywords, location, f_WT)
    print(f"[LinkedIn] Searching: {keywords} | {location}")

    try:
        page.goto(url, wait_until="domcontentloaded", timeout=30000)
        time.sleep(3)

        # Wait for job cards
        page.wait_for_selector(".jobs-search__results-list li, .job-card-container", timeout=15000)

        jobs = []
        cards = page.query_selector_all(".jobs-search__results-list li")

        if not cards:
            cards = page.query_selector_all(".job-card-container")

        print(f"[LinkedIn] Found {len(cards)} cards for {location}")

        for card in cards[:15]:  # first 15 results per search
            try:
                title_el   = card.query_selector(".base-search-card__title, .job-card-list__title")
                company_el = card.query_selector(".base-search-card__subtitle, .job-card-container__company-name")
                location_el = card.query_selector(".job-search-card__location, .job-card-container__metadata-item")
                link_el    = card.query_selector("a.base-card__full-link, a.job-card-list__title")

                title    = title_el.inner_text().strip()   if title_el    else "N/A"
                company  = company_el.inner_text().strip() if company_el  else "Unknown"
                loc_text = location_el.inner_text().strip() if location_el else location
                link     = link_el.get_attribute("href")   if link_el     else ""

                if link and "?" in link:
                    link = link.split("?")[0]

                jobs.append({
                    "title":    title,
                    "company":  company,
                    "location": loc_text,
                    "link":     link,
                })

            except Exception:
                continue

        return jobs

    except PlaywrightTimeout:
        print(f"[LinkedIn] Timeout for {location} — skipping")
        return []
    except Exception as e:
        print(f"[LinkedIn] Error: {e}")
        return []

def run():
    seen = sj.load()
    new_count = 0

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-blink-features=AutomationControlled",
                "--disable-dev-shm-usage",
            ]
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800},
            locale="en-US",
        )
        page = context.new_page()

        try:
            login(page)

            for search in LINKEDIN_SEARCHES:
                jobs = scrape_search(
                    page,
                    search["keywords"],
                    search["location"],
                    search.get("f_WT", "")
                )

                for job in jobs:
                    if not is_relevant(job["title"]):
                        continue

                    job_id = make_id(job["title"], job["company"], job["link"])

                    if job_id in seen:
                        continue

                    msg = format_job_message(
                        job["title"],
                        job["company"],
                        job["location"],
                        "LinkedIn",
                        job["link"] or LINKEDIN_BASE
                    )

                    if send_telegram(msg):
                        print(f"  [LinkedIn] Sent: {job['title']} @ {job['company']}")
                        new_count += 1

                    seen.add(job_id)
                    time.sleep(0.5)

                time.sleep(4)  # polite delay between searches

        except Exception as e:
            print(f"[LinkedIn] Fatal error: {e}")
            send_telegram(f"LinkedIn bot error: {e}")
        finally:
            browser.close()

    sj.save(seen)
    print(f"[LinkedIn] Done. New jobs: {new_count}")
    return new_count
