Running Event Exhibitors Scraper

A Scrapy-based spider that extracts exhibitor details from The Running Event website using profile URLs provided via CSV.

Features

Reads exhibitor profile URLs from a CSV file

Sends direct requests (no pagination or crawling)

Extracts:

Name

Booth number

Website

Categories

Phone

Social media link

Address

Requirements

Python 3.8+

Scrapy

pip install scrapy

Project Structure
aexhbit/
│── run_spider.py
│── exhibitors1.csv

CSV Format

The CSV must contain a column named url (or URL):

url
https://exhibitors.therunningevent.com/profile/xyz

Usage

Update the CSV path in the spider if needed, then run:

scrapy crawl run

Output

Data is yielded in structured JSON/dictionary format and can be exported to CSV or JSON using Scrapy feed exports.

Notes

No link extraction or pagination

Robust XPath + CSS selectors with fallbacks

Address normalized to a single line
