import scrapy
from scrapy.crawler import CrawlerProcess
from urllib.parse import urlencode

class AmazonSpider(scrapy.Spider):
    name = "amazon"
    allowed_domains = ["amazon.com"]

    def __init__(self, search_query=None, **kwargs):
        super().__init__(**kwargs)
        params = {'k': search_query}
        self.start_urls = [f"https://www.amazon.com/s?{urlencode(params)}"]

    def parse(self, response):
        for product in response.css("div.s-result-item"):
            product = {
                'title': product.css("span.a-text-normal::text").get(),
                'price': product.css("span.a-price-whole::text").get(),
                'cents': product.css("span.a-price-fraction::text").get(),
                'rating': product.css("span.a-icon-alt::text").get(),
                'link': response.urljoin(product.css("a.a-link-normal::attr(href)").get()),
            }
            if product['title'] and product['price']:
                yield product

        next_page = response.css("li.a-last a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

search_query = input("What are you looking for? ")
process = CrawlerProcess(settings={
    "FEEDS": {
        "amazon_products.json": {"format": "json"},
    },
    "USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.102 Safari/537.36",
    "ROBOTSTXT_OBEY": False,
})

process.crawl(AmazonSpider, search_query=search_query)
process.start()
