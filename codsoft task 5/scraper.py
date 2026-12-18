"""Web scraper for books.toscrape.com (a practice site made for scraping).
Collects title, category, price, rating, availability and product URL, then
exports a cleaned dataset to CSV and Excel.  Run:  python scraper.py
"""
import re, time, sys
from urllib.parse import urljoin
import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (educational scraping project)"}
RATING = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(url, retries=3, delay=1.0):
    for attempt in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=15)
            if r.status_code == 404:
                return None
            r.raise_for_status()
            r.encoding = "utf-8"          # avoids the "Â£" symbol problem
            return BeautifulSoup(r.text, "html.parser")
        except requests.RequestException as e:
            print(f"  retry {attempt + 1} for {url}: {e}")
            time.sleep(delay * (attempt + 1))
    return None


def parse_listing(soup, page_url, category):
    """Extract every book card from one listing page."""
    rows = []
    for card in soup.select("article.product_pod"):
        a = card.select_one("h3 a")
        rating_cls = card.select_one("p.star-rating")["class"]
        rating_word = next((c for c in rating_cls if c in RATING), None)
        rows.append({
            "title": a["title"].strip(),
            "category": category,
            "price_raw": card.select_one("p.price_color").get_text(strip=True),
            "rating": RATING.get(rating_word),
            "availability": card.select_one("p.availability").get_text(strip=True),
            "url": urljoin(page_url, a["href"]),
        })
    return rows


def get_categories():
    soup = get_soup(BASE)
    cats = []
    for a in soup.select("ul.nav-list ul li a"):
        cats.append((a.get_text(strip=True), urljoin(BASE, a["href"])))
    return cats


def scrape_category(name, url, delay=0.5):
    rows, page_url = [], url
    while page_url:
        soup = get_soup(page_url)
        if soup is None:
            break
        rows += parse_listing(soup, page_url, name)
        nxt = soup.select_one("li.next a")
        page_url = urljoin(page_url, nxt["href"]) if nxt else None
        time.sleep(delay)             # be polite to the server
    return rows


def clean(df):
    df = df.drop_duplicates(subset=["title", "category"]).copy()
    df["price"] = df["price_raw"].str.replace(r"[^\d.]", "", regex=True).astype(float)
    df["in_stock"] = df["availability"].str.contains("In stock", case=False)
    df["title"] = df["title"].str.strip()
    df = df.drop(columns=["price_raw", "availability"])
    df = df.dropna(subset=["price", "rating"]).reset_index(drop=True)
    return df


def main(limit_categories=None):
    cats = get_categories()
    if limit_categories:
        cats = cats[:limit_categories]
    all_rows = []
    for i, (name, url) in enumerate(cats, 1):
        print(f"[{i}/{len(cats)}] {name}")
        all_rows += scrape_category(name, url)
    df = clean(pd.DataFrame(all_rows))
    df.to_csv("data/books_clean.csv", index=False, encoding="utf-8")
    df.to_excel("data/books_clean.xlsx", index=False)
    print(f"Saved {len(df)} books to data/books_clean.csv and .xlsx")
    return df


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else None   # e.g. python scraper.py 3
    main(n)
