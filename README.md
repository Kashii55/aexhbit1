 # 🏃 Running Event Exhibitors Scraper

A Scrapy-based spider that extracts exhibitor details from [The Running Event](https://therunningevent.com) website using profile URLs provided via CSV.

---

## Features

- Reads exhibitor profile URLs from a CSV input file
- Sends direct requests — no pagination or crawling required
- Extracts the following per exhibitor:
  - Name
  - Booth number
  - Website
  - Categories
  - Phone
  - Social media link
  - Address (normalized to a single line)
- Robust XPath + CSS selectors with fallbacks for missing fields

---

## Requirements

- Python 3.8+
- Scrapy

```bash
pip install scrapy
```

---

## Project Structure

```
aexhbit/
├── spiders/
│   └── run.py           # Main spider
├── items.py
├── pipelines.py
├── settings.py
├── middlewares.py
└── __init__.py
exhibitors1.csv          # Input CSV with exhibitor URLs
run_spider.py            # Runner script
scrapy.cfg
```

---

## CSV Format

The input CSV must contain a column named `url` (or `URL`):

```csv
url
https://exhibitors.therunningevent.com/profile/xyz
https://exhibitors.therunningevent.com/profile/abc
```

---

## Usage

Update the CSV path in the spider if needed, then run:

```bash
scrapy crawl run
```

### Export to CSV

```bash
scrapy crawl run -o exhibitors.csv
```

### Export to JSON

```bash
scrapy crawl run -o exhibitors.json
```

---

## Output Fields

| Field         | Description                          |
|---------------|--------------------------------------|
| `name`        | Exhibitor / company name             |
| `booth`       | Booth number at the event            |
| `website`     | Company website URL                  |
| `categories`  | Product/service categories           |
| `phone`       | Contact phone number                 |
| `social`      | Social media link                    |
| `address`     | Full address, normalized to one line |

---

## Notes

- No link extraction or pagination — direct profile requests only
- Address is normalized to a single line for clean output
- Scrapy feed exports handle CSV/JSON output automatically

---

## License

For educational and personal use only. Respect The Running Event's terms of service and `robots.txt`.
