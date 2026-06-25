import feedparser
import time
from config import RSS_FEEDS, CV_KEYWORDS
from notifier import send_telegram, format_job_message
import seen_jobs as sj

def is_relevant(title, summary=""):
    text = (title + " " + summary).lower()
    return any(kw in text for kw in CV_KEYWORDS)

def run():
    seen = sj.load()
    new_count = 0

    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            source = feed.feed.get("title", feed_url.split("/")[2])
            print(f"[RSS] Checking: {source} ({len(feed.entries)} entries)")

            for entry in feed.entries:
                job_id  = entry.get("id") or entry.get("link", "")
                title   = entry.get("title", "No title")
                link    = entry.get("link", "")
                summary = entry.get("summary", "")

                if job_id in seen:
                    continue

                if not is_relevant(title, summary):
                    seen.add(job_id)
                    continue

                company  = entry.get("author", "Unknown Company")
                location = "Remote"

                msg = format_job_message(title, company, location, source, link)
                if send_telegram(msg):
                    print(f"  [RSS] Sent: {title}")
                    new_count += 1

                seen.add(job_id)
                time.sleep(1)

        except Exception as e:
            print(f"[RSS] Feed error ({feed_url[:50]}): {e}")

    sj.save(seen)
    print(f"[RSS] Done. New jobs: {new_count}")
    return new_count
