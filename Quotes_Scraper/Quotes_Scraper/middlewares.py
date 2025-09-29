# Define here the models for your spider middleware
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/spider-middleware.html

from scrapy import signals

# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class QuotesScraperSpiderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the spider middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_spider_input(self, response, spider):
        # Called for each response that goes through the spider
        # middleware and into the spider.

        # Should return None or raise an exception.
        return None

    def process_spider_output(self, response, result, spider):
        # Called with the results returned from the Spider, after
        # it has processed the response.

        # Must return an iterable of Request, or item objects.
        for i in result:
            yield i

    def process_spider_exception(self, response, exception, spider):
        # Called when a spider or process_spider_input() method
        # (from other spider middleware) raises an exception.

        # Should return either None or an iterable of Request or item objects.
        pass

    async def process_start(self, start):
        # Called with an async iterator over the spider start() method or the
        # maching method of an earlier spider middleware.
        async for item_or_request in start:
            yield item_or_request

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)


class QuotesScraperDownloaderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the downloader middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_request(self, request, spider):
        # Called for each request that goes through the downloader
        # middleware.

        # Must either:
        # - return None: continue processing this request
        # - or return a Response object
        # - or return a Request object
        # - or raise IgnoreRequest: process_exception() methods of
        #   installed downloader middleware will be called
        return None

    def process_response(self, request, response, spider):
        # Called with the response returned from the downloader.

        # Must either;
        # - return a Response object
        # - return a Request object
        # - or raise IgnoreRequest
        return response

    def process_exception(self, request, exception, spider):
        # Called when a download handler or a process_request()
        # (from other downloader middleware) raises an exception.

        # Must either:
        # - return None: continue processing this exception
        # - return a Response object: stops process_exception() chain
        # - return a Request object: stops process_exception() chain
        pass

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)


from urllib.parse import urlencode
from random import randint
import requests


class ScrapeOpsFakeHeadersMiddleware:

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.settings)

    def __init__(self, settings):
        # Fetch settings
        self.scrapeops_api_key = settings.get("SCRAPEOPS_API_KEY")
        self.scrapeops_user_agent_endpoint = settings.get(
            "SCRAPEOPS_FAKE_USER_AGENT_ENDPOINT",
            "http://headers.scrapeops.io/v1/user-agents?",
        )
        self.scrapeops_browser_header_endpoint = settings.get(
            "SCRAPEOPS_FAKE_BROWSER_HEADER_ENDPOINT",
            "http://headers.scrapeops.io/v1/browser-headers?",
        )
        self.scrapeops_fake_headers_active = settings.get(
            "SCRAPEOPS_FAKE_HEADERS_ENABLED", False
        )
        self.scrapeops_num_results = settings.get("SCRAPEOPS_NUM_RESULTS")

        # Initialize the lists
        self.user_agents_list = []
        self.headers_list = []

        # Fetch the lists
        self._get_user_agents_list()
        self._get_browser_headers_list()

        # Enable/disable middleware based on API key and setting
        self._scrapeops_fake_headers_enabled()

    def _get_user_agents_list(self):
        """Fetch the list of fake User-Agents."""
        payload = {"api_key": self.scrapeops_api_key}
        if self.scrapeops_num_results is not None:
            payload["num_results"] = self.scrapeops_num_results
        response = requests.get(
            self.scrapeops_user_agent_endpoint, params=urlencode(payload)
        )
        json_response = response.json()
        self.user_agents_list = json_response.get("result", [])

    def _get_browser_headers_list(self):
        """Fetch the list of fake browser headers."""
        payload = {"api_key": self.scrapeops_api_key}
        if self.scrapeops_num_results is not None:
            payload["num_results"] = self.scrapeops_num_results
        response = requests.get(
            self.scrapeops_browser_header_endpoint, params=urlencode(payload)
        )
        json_response = response.json()
        self.headers_list = json_response.get("result", [])

    def _get_random_user_agent(self):
        """Randomly pick a User-Agent."""
        random_index = randint(0, len(self.user_agents_list) - 1)
        return self.user_agents_list[random_index]

    def _get_random_browser_header(self):
        """Randomly pick browser headers."""
        random_index = randint(0, len(self.headers_list) - 1)
        return self.headers_list[random_index]

    def _scrapeops_fake_headers_enabled(self):
        """Check if the middleware should be enabled."""
        if (
            self.scrapeops_api_key is None
            or self.scrapeops_api_key == ""
            or self.scrapeops_fake_headers_active == False
        ):
            self.scrapeops_fake_headers_active = False
        else:
            self.scrapeops_fake_headers_active = True

    def process_request(self, request, spider):
        """Modify the request by adding fake headers."""
        if self.scrapeops_fake_headers_active:
            # Randomize and set the User-Agent header
            random_user_agent = self._get_random_user_agent()
            request.headers["User-Agent"] = random_user_agent

            # Randomize and set the other browser headers
            random_browser_header = self._get_random_browser_header()
            for header, value in random_browser_header.items():
                request.headers[header] = value

        print(f"\nHeaders: {header}, User-Agent: {random_user_agent}")
