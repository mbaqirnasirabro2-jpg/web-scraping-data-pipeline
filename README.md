# Web Scraping Data Pipeline

A Python web scraping and data cleaning pipeline that fetches country records from `scrapethissite.com`, parses HTML using `BeautifulSoup`, processes data with `pandas`, and exports a clean CSV dataset.

## Tech Stack

- **Language:** Python
- **HTTP & Parsing:** `requests`, `BeautifulSoup4`
- **Data Processing:** `pandas`

## Project Structure

```text
web-scraping-data-pipeline/
├── data/
│   └── countries_data.csv
├── src/
│   └── scraper.py
├── .gitignore
├── README.md
└── requirements.txt
