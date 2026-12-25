"""
Public quote scraper using requests + BeautifulSoup.

Source: https://quotes.toscrape.com/
This site is explicitly provided for practicing web scraping.
The script requests one page at a time, checks HTTP errors, extracts
quote text/author/tags, and saves clean JSON and TXT outputs.
"""

import json
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
PAGES_TO_FETCH = 2
REQUEST_DELAY_SECONDS = 1
OUTPUT_DIR = Path("output")

# Keep selectors in one place so they are easy to update.
SELECTORS = {
    "quote_card": "div.quote",
    "quote_text": "span.text",
    "author": "small.author",
    "tags": "div.tags a.tag",
}

HEADERS = {
    "User-Agent": "EducationalQuoteScraper/1.0 (student learning project)"
}


def fetch_page(url: str) -> str:
    """Fetch a public page and return its HTML."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as exc:
        print(f"Request failed for {url}: {exc}")
        return ""


def extract_quotes(html: str) -> list[dict]:
    """Extract quote, author, and tags from one page of HTML."""
    soup = BeautifulSoup(html, "html.parser")
    records = []

    for card in soup.select(SELECTORS["quote_card"]):
        quote_node = card.select_one(SELECTORS["quote_text"])
        author_node = card.select_one(SELECTORS["author"])

        # Check for missing elements before calling get_text().
        if quote_node is None or author_node is None:
            continue

        tag_nodes = card.select(SELECTORS["tags"])
        records.append({
            "quote": quote_node.get_text(" ", strip=True),
            "author": author_node.get_text(" ", strip=True),
            "tags": [tag.get_text(" ", strip=True) for tag in tag_nodes],
        })

    return records


def save_outputs(records: list[dict]) -> None:
    """Save records as readable JSON and plain text."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    json_path = OUTPUT_DIR / "quotes.json"
    txt_path = OUTPUT_DIR / "quotes.txt"

    with json_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)

    with txt_path.open("w", encoding="utf-8") as file:
        for number, item in enumerate(records, start=1):
            file.write(f'{number}. "{item["quote"]}"\n')
            file.write(f'   — {item["author"]}\n')
            if item["tags"]:
                file.write(f'   Tags: {", ".join(item["tags"])}\n')
            file.write("\n")

    print(f"Saved {len(records)} quotes to {json_path} and {txt_path}")


def main() -> None:
    all_records = []

    for page_number in range(1, PAGES_TO_FETCH + 1):
        url = f"{BASE_URL}/page/{page_number}/"
        print(f"Fetching: {url}")

        html = fetch_page(url)
        if not html:
            continue

        page_records = extract_quotes(html)
        all_records.extend(page_records)

        # Be polite: pause between page requests, not after the last page.
        if page_number < PAGES_TO_FETCH:
            time.sleep(REQUEST_DELAY_SECONDS)

    save_outputs(all_records)


if __name__ == "__main__":
    main()
