# settings.py

BOT_NAME = "spider_quotes"

SPIDER_MODULES = ["spider_quotes.spiders"]
NEWSPIDER_MODULE = "spider_quotes.spiders"

ROBOTSTXT_OBEY = False

# Selenium settings
DOWNLOADER_MIDDLEWARES = {
    "scrapy_selenium.SeleniumMiddleware": 800
}

# Scrapy-Selenium settings
SELENIUM_DRIVER_NAME = "chrome"
SELENIUM_DRIVER_EXECUTABLE_PATH = r"C:\Users\Lhynzkie\Downloads\chromedriver-win64\chromedriver.exe"
SELENIUM_DRIVER_ARGUMENTS = [
    "--headless",        # run in headless mode
    "--no-sandbox",
    "--disable-gpu",
    "--disable-dev-shm-usage"
]

# Output format settings
FEEDS = {
    "data01.json": {"format": "json", "overwrite": True}
}
