
# Web Scraper for Quotes

## Project Overview
This project is a Python-based web scraper that extracts quotes, authors, and tags from the Quotes to Scrape practice website.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON
- HTML

## Features
- Extracts quotes and author names.
- Collects tags associated with each quote.
- Scrapes multiple pages automatically.
- Handles HTTP request errors.
- Saves scraped data in JSON and TXT formats.
- Displays summary statistics.

## Website Used
https://quotes.toscrape.com/

This is a practice website designed for learning web scraping.

## Project Structure

```text
Web Scraper for Headlines & Quotes/
│
├── scraper.py
├── quotes.json
├── quotes.txt
├── README.md
└── .venv/
```

## Installation

Install the required libraries:

```bash
python -m pip install requests beautifulsoup4
```

## How to Run

```bash
python scraper.py
```

## Output
- quotes.json – Stores scraped quotes in JSON format.
- quotes.txt – Stores quotes in readable text format.
- Terminal – Displays scraping summary.

## Responsible Scraping
- Used a practice website for educational purposes.
- Added a descriptive User-Agent.
- Added a 10-second request timeout.
- Included HTTP error handling.
- Added a 1-second delay between pages.

## Author
Niranjana S
