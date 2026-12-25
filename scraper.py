import argparse
import csv
import json
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

DEFAULT_URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "SynentTask8Scraper/1.0"}


def clean_quote(text):
    text = text.replace("\ufffd", '"')
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2018", "'").replace("\u2019", "'")
    return text


def scrape_quotes(url, max_pages=10):
    """Scrape quotes and follow the site's next-page links."""
    records = []
    current_url = url
    pages_scraped = 0

    while current_url and pages_scraped < max_pages:
        response = requests.get(current_url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")

        for item in soup.select("div.quote"):
            text = item.select_one("span.text")
            author = item.select_one("small.author")
            tags = [tag.get_text(strip=True) for tag in item.select("a.tag")]
            if text and author:
                records.append({
                    "quote": clean_quote(text.get_text(strip=True)),
                    "author": author.get_text(strip=True),
                    "tags": tags,
                })

        pages_scraped += 1
        next_link = soup.select_one("li.next a")
        current_url = urljoin(current_url, next_link["href"]) if next_link else None

    return records


def save_csv(records, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["quote", "author", "tags"])
        writer.writeheader()
        for record in records:
            writer.writerow({
                "quote": record["quote"],
                "author": record["author"],
                "tags": ", ".join(record["tags"]),
            })


def save_json(records, output_file):
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="Scrape quotes, authors and tags into CSV or JSON"
    )
    parser.add_argument("url", nargs="?", default=DEFAULT_URL)
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--output", default="scraped_quotes")
    parser.add_argument("--pages", type=int, default=10)
    args = parser.parse_args()

    if args.pages < 1:
        parser.error("--pages must be at least 1")

    try:
        records = scrape_quotes(args.url, args.pages)
        if not records:
            print("No quote records found.")
            return

        output = Path(f"{args.output}.{args.format}")
        if args.format == "csv":
            save_csv(records, output)
        else:
            save_json(records, output)
        print(f"Saved {len(records)} records to {output}")
    except requests.RequestException as error:
        print(f"Network error: {error}")
    except OSError as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()
