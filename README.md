# BeautifulSoup Quote Scraper

A beginner-friendly Python project that fetches public quote pages and extracts quote text, author names, and tags with `requests` and `BeautifulSoup`.

## Source and permission note

Source: https://quotes.toscrape.com/

This is a public demonstration website intended for practicing web scraping. The script only reads publicly accessible pages, does not log in, and does not collect personal data. It makes two page requests with a one-second pause between them. Before adapting the project to another website, review that site's Terms of Service, robots.txt, and applicable laws. Public visibility alone does not automatically grant permission to scrape or republish content.

## Features

- Sends HTTP GET requests with a timeout and a descriptive User-Agent.
- Handles request errors with `raise_for_status()` and exception handling.
- Parses HTML using BeautifulSoup.
- Extracts quote text, author, and tags using CSS selectors.
- Checks that required elements exist before calling `get_text()`.
- Keeps CSS selectors together in one dictionary for easy maintenance.
- Saves clean `quotes.json` and `quotes.txt` files.

## Requirements

- Python 3.9+
- `requests`
- `beautifulsoup4`

## Setup and run

```bash
python -m pip install requests beautifulsoup4
python scraper.py
```

The script fetches the first two pages and creates:

```text
output/
  quotes.json
  quotes.txt
```

## Example JSON structure

```json
[
  {
    "quote": "A quote extracted from the page",
    "author": "Author name",
    "tags": ["tag-one", "tag-two"]
  }
]
```

The exact records depend on the live page when the script runs.

## Project structure

```text
beautifulsoup-quote-scraper/
├── scraper.py
├── README.md
└── output/
    ├── quotes.json
    └── quotes.txt
```

## Responsible scraping checklist

- Use public pages only; never bypass login or access controls.
- Check the target site's terms and robots.txt.
- Avoid personal or sensitive data.
- Keep request volume low and add delays.
- Do not republish scraped content without checking its copyright/licensing conditions.
