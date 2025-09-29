# Quotes Scraper

A Scrapy project to scrape quotes, authors, and tags from [Quotes to Scrape](https://quotes.toscrape.com/). The project supports pagination, cleans data, and formats tags.

## Features

* Scrapes quotes, authors, and tags.
* Handles multiple pages automatically.
* Cleans tags and capitalizes them.
* Uses rotating proxies and fake headers to avoid blocking.
* Configurable pipelines for data processing.
* Exports data with UTF-8 encoding.

## Requirements

* Python 3.7+
* Scrapy
* ScrapeOps middleware (for fake headers)
* Rotating Proxies middleware

Install dependencies:

```bash
pip install scrapy scrapy-rotating-proxies
```

## Project Structure

* **spiders/quotespider.py** – Main spider to crawl quotes.
* **items.py** – Defines the `QuotesScraperItem`.
* **pipelines.py** – Cleans and formats scraped items.
* **settings.py** – Scrapy project settings including middleware, proxies, and API keys.

## How to Run

1. Set your ScrapeOps API key in `settings.py`:

```python
SCRAPEOPS_API_KEY = "Your API key"
```

2. Run the spider:

```bash
scrapy crawl quotespider -o quotes.json
```

* `quotes.json` will contain all the scraped data.
* You can change the output format to CSV, JSON, or XML.

## Notes

* **Tags** field is capitalized and whitespace is removed.
* **Quote** field preserves the original text formatting.
* Pagination is handled automatically.
* Proxies and fake headers are used to reduce the chance of blocking.

## Settings Highlights

* `CONCURRENT_REQUESTS_PER_DOMAIN = 1` and `DOWNLOAD_DELAY = 1` for polite scraping.
* Rotating proxies are configurable in `ROTATING_PROXY_LIST`.
* ScrapeOps middleware enables fake user-agent and browser headers.