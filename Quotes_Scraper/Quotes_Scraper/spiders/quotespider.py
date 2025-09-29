import scrapy
from Quotes_Scraper.items import QuotesScraperItem


class QuotespiderSpider(scrapy.Spider):
    name = "quotespider"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        quotes = response.css("div.quote")
        for quote in quotes:
            item = QuotesScraperItem()
            item["Quote"] = quote.css("span.text::text").get()
            item["Tags"] = quote.xpath(
                ".//div[@class='tags']/a[@class='tag']/text()"
            ).getall()
            item["Author"] = quote.xpath(
                "//span[@class='text']/following-sibling::span//small[@class='author']/text()"
            ).get()

            yield item

        next_page_url = response.css("li.next a::attr(href)").get()

        if next_page_url:
            next_page_url = response.urljoin(next_page_url)
            yield response.follow(next_page_url, callback=self.parse)
