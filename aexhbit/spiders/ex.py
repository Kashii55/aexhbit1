import os
import csv
import scrapy


class RunningEventSpider(scrapy.Spider):
    name = "run"
    allowed_domains = ["exhibitors.therunningevent.com"]

    # Edit this path if needed (you can also pass it via attribute when running)
    csv_path = r"C:\Users\DELL\Documents\Scrapy\aexhbit\exhibitors1.csv"

    def start_requests(self):
        """Read URLs from CSV and request them directly (no pagination, no link extraction)."""
        if not os.path.exists(self.csv_path):
            self.logger.error("CSV file not found: %s", self.csv_path)
            return

        with open(self.csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # supports header 'url' or 'URL' or if no header uses first column value
                url = row.get("url") or row.get("URL") or (next(iter(row.values())).strip() if row else None)
                if not url:
                    continue
                url = url.strip()
                if url:
                    yield scrapy.Request(url=url, callback=self.parse_detail, dont_filter=True)

    def parse_detail(self, response):
        def extract_by_label(label):
            xpath = (
                f"string(//div[contains(@class,'tab-content')]"
                f"//div[contains(@id,'profile_') and contains(@id,'contact')]"
                f"//div[contains(@class,'row') and .//div[contains(@class,'text-secondary') and normalize-space(.)='{label}']]"
                f"//div[contains(@class,'profileResponse')])"
            )
            return response.xpath(xpath).get(default="").strip()

        # Try the visible-tab CSS first, then fall back to label-based extraction
        categories_css = response.css(".tab-pane.show.active .mb-3 ~ .mb-3 + .mb-3 .profileResponse::text").get()
        if not categories_css:
            categories_css = extract_by_label("Categories (5)") or extract_by_label("Categories")

        social_link = response.css("a[class='social-media-link']::attr(href)").get()
        # normalize address to single line
        raw_address = extract_by_label("Address")
        address = raw_address.replace("\n", ", ").strip() if raw_address else ""


        yield {
            "url": response.url,
            "Name": response.xpath(
                "string(//div[contains(@class,'row') and .//div[contains(@class,'text-secondary') and normalize-space(.)='Name']]//div[contains(@class,'profileResponse')])"
            ).get(default="").strip(),
            "Booth": response.css('span.generic-option a::text').get(default="").strip(),
            "Website": response.css('div.profileResponse a::attr(href)').get(default="").strip(),
            "categories": (categories_css or "").strip(),
            "phone": extract_by_label("Phone"),
            "social_link": social_link,
            "address": address,
        }
