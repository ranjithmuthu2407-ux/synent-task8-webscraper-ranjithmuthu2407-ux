import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from bs4 import BeautifulSoup

import scraper


class FakeResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        return None


class ScraperTests(unittest.TestCase):
    @patch("scraper.requests.get")
    def test_scrape_quotes_follows_next_page(self, mock_get):
        first = """
        <html><body>
          <div class="quote"><span class="text">First quote</span>
          <small class="author">Author One</small><a class="tag">tag1</a></div>
          <li class="next"><a href="/page/2/">Next</a></li>
        </body></html>
        """
        second = """
        <html><body>
          <div class="quote"><span class="text">Second quote</span>
          <small class="author">Author Two</small><a class="tag">tag2</a></div>
        </body></html>
        """
        mock_get.side_effect = [FakeResponse(first), FakeResponse(second)]

        records = scraper.scrape_quotes("https://quotes.toscrape.com/", max_pages=10)

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["author"], "Author One")
        self.assertEqual(records[1]["tags"], ["tag2"])

    def test_save_csv_and_json(self):
        records = [{
            "quote": "Test quote",
            "author": "Test author",
            "tags": ["python", "scraping"],
        }]
        with tempfile.TemporaryDirectory() as directory:
            csv_file = Path(directory) / "quotes.csv"
            json_file = Path(directory) / "quotes.json"
            scraper.save_csv(records, csv_file)
            scraper.save_json(records, json_file)

            with csv_file.open(newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
            with json_file.open(encoding="utf-8") as file:
                json_rows = json.load(file)

            self.assertEqual(rows[0]["quote"], "Test quote")
            self.assertEqual(rows[0]["tags"], "python, scraping")
            self.assertEqual(json_rows, records)


if __name__ == "__main__":
    unittest.main()
