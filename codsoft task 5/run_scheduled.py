"""Bonus automation: run the scraper and keep a dated copy of each result.
Schedule on Windows: Task Scheduler -> Create Basic Task -> Daily -> Start a program:
    python C:\\path\\to\\run_scheduled.py
Schedule on Linux/Mac (cron, daily at 9 AM):  0 9 * * * python3 /path/run_scheduled.py
"""
import shutil, datetime, scraper

df = scraper.main()
stamp = datetime.date.today().isoformat()
shutil.copy("data/books_clean.csv", f"data/books_{stamp}.csv")
print("Archived", f"data/books_{stamp}.csv")
