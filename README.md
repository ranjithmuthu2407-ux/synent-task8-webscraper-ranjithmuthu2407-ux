# Task 8 - Web Scraper

A Python web scraper that extracts quotes, authors and tags from a website and exports structured results to CSV or JSON.

## Features

- Uses `requests` and `BeautifulSoup`
- Follows pagination links automatically
- Supports CSV and JSON output
- Limits scraping by page count
- Handles network and file errors
- Uses a descriptive User-Agent header

## Requirements

- Python 3.9+

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run

Scrape up to 10 pages as CSV:

```powershell
python scraper.py
```

Scrape 3 pages as JSON:

```powershell
python scraper.py https://quotes.toscrape.com/ --format json --output quotes --pages 3
```

Scrape a custom page:

```powershell
python scraper.py "https://quotes.toscrape.com/" --format csv --output my_quotes --pages 2
```

## Command options

| Option | Description | Default |
|---|---|---|
| `url` | Website URL to scrape | quotes.toscrape.com |
| `--format` | `csv` or `json` | `csv` |
| `--output` | Output file name without extension | `scraped_quotes` |
| `--pages` | Maximum number of pages | `10` |

## Output

CSV and JSON files contain `quote`, `author`, and `tags`.

## Demo Output

[View demo_output.json](demo_output.json)

The demo file contains 20 scraped records from two pages.

## Note

Only scrape websites you are authorized to access and review the target site's terms and robots policy.
