import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
import json, os

class Matches(scrapy.Spider):
    name = 'Matches'
    start_urls = []
    def __init__(self, url, **kwargs):
        super().__init__(self.name, **kwargs)
        self.start_urls = [url]

    def parse(self, response):
        matches_data = response.css(".ds-items-center .ds-my-1 img+ .ds-truncate::text").getall()
        matches_data = list(zip(matches_data[::2], matches_data[1::2]))
        yield {"matches_datas":matches_data}

def run_spider(url):
    output_file = 'matches.json'
    if os.path.exists(output_file):
        os.remove(output_file)
    settings = get_project_settings()
    settings.set('FEED_FORMAT', 'json')
    settings.set('FEED_URI', output_file)
    crawler = CrawlerProcess(settings)
    crawler.crawl(Matches, url)
    crawler.start()

if __name__ == "__main__":
    run_spider("https://www.espncricinfo.com/series/icc-cricket-world-cup-2023-24-1367856/match-schedule-fixtures-and-results")
    with open("matches.json") as f:
        my_json = json.load(f)
        print("#"*20)
        print(my_json)