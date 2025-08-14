import scrapy
from scrapy_selenium import SeleniumRequest
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


class SeleniumTestSpider(scrapy.Spider):
    name = "selenium_test"
    start_urls = ["https://quotes.toscrape.com/js/"]

    def start_requests(self):
        for url in self.start_urls:
            yield SeleniumRequest(url=url, callback=self.parse)

    def parse(self, response):
        driver = response.meta["driver"]

        while True:
            # Get all quotes on the current page
            quotes = driver.find_elements(By.CLASS_NAME, "quote")
            self.logger.info(f"Found {len(quotes)} quotes on page")

            for quote in quotes:
                text = quote.find_element(By.CLASS_NAME, "text").text.strip()
                author = quote.find_element(By.CLASS_NAME, "author").text.strip()
                tags = [
                    tag.text.strip()
                    for tag in quote.find_elements(By.CLASS_NAME, "tag")
                ]

                yield {
                    "text": text,
                    "author": author,
                    "tags": tags
                }

            # Move to the next page if available
            try:
                next_button = driver.find_element(By.CLASS_NAME, "next")
                next_link = next_button.find_element(By.TAG_NAME, "a")
                next_link.click()
            except NoSuchElementException:
                self.logger.info("No more pages found. Stopping.")
                break
