# CODSOFT Task 5: Web Data Extraction and Analysis

## Objective
Collect data from a public website with Python, clean it into a structured dataset, analyse trends, and automate the export.

## Source
[books.toscrape.com](https://books.toscrape.com/), a public website built for practising web scraping.

## Tools
Python, Requests, BeautifulSoup, Pandas, Matplotlib, Seaborn, OpenPyXL.

## What was extracted
Title, category, price, star rating, stock availability and product URL for every book across all categories (about 1,000 books).

## Approach
1. **Scraping** (`scraper.py`): loops through every category and its pages, with retries, a polite delay and a custom User-Agent.
2. **Cleaning:** removes duplicates, converts prices like "£51.77" to numbers, converts rating words (One to Five) to 1-5, turns availability into a True/False column.
3. **Exploratory analysis** (notebook): price distribution, category comparison, rating vs price, stock availability.
4. **Bonus automation:** exports CSV and Excel automatically; `run_scheduled.py` can run daily and keep dated copies.

## Key Insights
> Fill these in after running the notebook, using your actual numbers, for example:
- Total books scraped: ___ across ___ categories.
- Average price: £___; most books fall between £___ and £___.
- Category with the most books: ___; most expensive category on average: ___.
- Most common rating: ___ stars. Correlation between price and rating: ___ (close to 0 means price does not predict rating).
- ___% of books are in stock.

## How to run
```
pip install -r requirements.txt
python scraper.py          # scrape everything (add a number, e.g. 3, to test 3 categories)
jupyter notebook           # open CODSOFT_TASK5_Web_Scraping.ipynb and run all cells
python run_scheduled.py    # bonus: scrape and archive a dated copy
```

## Files
- `scraper.py`, `run_scheduled.py`, `requirements.txt`
- `CODSOFT_TASK5_Web_Scraping.ipynb`
- `data/` (CSV and Excel output)
- `charts/`

## Ethics
The site is intended for scraping practice. The scraper adds delays between requests and identifies itself with a User-Agent.
