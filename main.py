import sys
from datetime import datetime
from notifier import send_telegram
import rss_scraper
import linkedin_scraper

def run_all():
    print(f"\n{'='*50}")
    print(f"Job Bot run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}\n")

    rss_count      = rss_scraper.run()
    linkedin_count = linkedin_scraper.run()
    total          = rss_count + linkedin_count

    print(f"\nTotal new jobs sent: {total}")

def main():
    if "--once" in sys.argv:
        run_all()
        return

    import schedule, time
    print("Job Bot started (scheduler mode)")
    send_telegram("Job bot started! Monitoring LinkedIn + Indeed + Rozee.pk + Remote OK...")

    run_all()
    schedule.every(30).minutes.do(run_all)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
