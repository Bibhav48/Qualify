import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
import json, os

class PointsTable(scrapy.Spider):
    name = 'PointsTable'
    start_urls = []
    def __init__(self, url, **kwargs):
        super().__init__(self.name, **kwargs)
        self.start_urls = [url]

    def parse(self, response):
        output = {}
        nrr = []
        for i in range(1,20,2):
            datas=response.css('#page-wrapper > div:nth-child(7) > div.cb-col-67.cb-col.cb-left.cb-hm-rght > table > tbody > tr:nth-child({})'.format(i))
            for data in datas:
                nrr.append(data.css("td:nth-child(8)::text").get())
                output.update(**{
                    data.css(".cb-col-84::text").get():int(data.css("td:nth-child(7)::text").get()),
                    })
        yield output

        output2 = {}
        for team,nrr_val in zip(output,nrr):
            output2.update(**{
                team: float(nrr_val),
                })
        yield output2


    

# Run the spider
def run_spider(url):
    output_file = 'points_table.json'
    if os.path.exists(output_file):
        os.remove(output_file)
    settings = get_project_settings()
    settings.set('FEED_FORMAT', 'json')
    settings.set('FEED_URI', output_file)
    crawler = CrawlerProcess(settings)
    crawler.crawl(PointsTable, url)
    crawler.start()


if __name__ == "__main__":
    run_spider("https://www.cricbuzz.com/cricket-series/6732/icc-cricket-world-cup-2023/points-table")
    with open("points_table.json") as f:
        my_json = json.load(f)
        print("#"*20)
        print(my_json)