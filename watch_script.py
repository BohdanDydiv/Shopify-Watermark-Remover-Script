import scrapy
from datetime import datetime
import re
import random
from urllib.parse import urlencode

class WatchScriptSpider(scrapy.Spider):
    name = "watch_script"

    custom_settings = {'ROBOTSTXT_OBEY': False,
                       'RETRY_TIMES': 5,
                       'DOWNLOAD_DELAY': 0.5,
                       'HTTPERROR_ALLOW_ALL': True,
                       'FEED_URI': f'outputs/watch_data_{datetime.now().strftime("%d_%b_%Y_%H_%M_%S")}.csv',
                       'FEED_FORMAT': 'csv',
                       'FEED_EXPORT_ENCODING': 'utf-8'}

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        'priority': 'u=0, i',
        'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
    }

    def start_requests(self):
        url='https://www.thewatchcompany.com/brand/'
        yield scrapy.Request(url=url, headers=self.headers, callback=self.parse)

    def parse(self, response):
        categories = response.xpath('//div[@class="brand-context"]//ul//li')
        for each_cat in categories[:]:
            brands = ["Ball", "Briston", "Bulova", "Carven", "Chaumet", "Coach", "Corum", "Cvstos", "Daniel Wellington",
                      "Davosa", "Delma", "DUFA", "Edox", "Fendi", "Festina", "Folli Follie", "Franck Muller",
                      "Gaga Milano", "Garmin", "Guess", "Hydrogen", "HYT", "Jaguar", "Maserati", "Nixon", "Zeppelin",
                      "Versace", "UNDONE", "Tendence", "Snyper", "Suunto", "Rotary", "Roger Dubuis"]

            brands_lower = [b.lower() for b in brands]
            brand_name = each_cat.xpath('.//a/text()').get('').strip()
            if brand_name.lower() not in brands_lower:
                print(brand_name)
                brand_link= each_cat.xpath('.//a/@href').get('').strip()
                print(brand_link)
                yield scrapy.Request(url=brand_link, headers=self.headers, callback=self.listing_page
                                     ,meta={'brand_name':brand_name})


    def listing_page(self, response):
        listing_div= response.xpath('//div[@id="product-list"]//figure')
        for each_listing in listing_div[:]:
            product_id= each_listing.xpath('.//@data-id-product').get('').strip()
            link = each_listing.xpath('./a/@href').get('').strip()
            brand_name = each_listing.xpath('.//div[@class="brand_name"]/text()').get('').strip()
            family = each_listing.xpath('.//div[@class="family_name"]/text()').get('').strip()
            ref = each_listing.xpath('.//div[@class="wh-ref"]/text()').get('').strip()
            title = each_listing.xpath('.//div[@class="product-name"]/p/text()').get('').strip()
            price = each_listing.xpath('.//span[@class="price"]/text()').get('').strip()
            yield scrapy.Request(url=link, headers=self.headers, callback=self.details_page,
                                 meta={
                                     'product_id': product_id,'link': link,'brand_name': brand_name,
                                     'family': family,'ref': ref,'title': title,'price': price
                                 })

        next_page = response.xpath('(//a[@rel="next"])[2]/@href').get('')
        if next_page:
            yield scrapy.Request(url=next_page, headers=self.headers, callback=self.listing_page)

    def details_page(self, response):
        product_id = response.meta.get('product_id', '')
        link = response.meta.get('link', '')
        brand_name = response.meta.get('brand_name', '')
        ref = response.meta.get('ref', '')
        title = response.meta.get('title', '')
        price = response.meta.get('price', '')
        images_list= response.xpath("//div[@id='thumbnail-slider']//a[contains(@class,'image-thumbnail-box')]/@href").getall()
        series= response.xpath('//span[contains(text(),"Series")]//following::div[1]/span/a/text()').get('').strip()
        diameter= response.xpath('//span[contains(text(),"Diameter")]//following::div[1]/span/text()').get('').strip()
        colour= response.xpath('//span[contains(text(),"Colour")]//following::div[1]/span/text()').get('').strip()
        material= response.xpath('//span[contains(text(),"Material")]//following::div[1]/span/text()').get('').strip()
        model = response.xpath('//span[contains(text(),"Model")]//following::div[1]/span/text()').get('').strip()
        comeplte_title=f'{series} {diameter} {colour} Dial in {material} {model}'
        new_slug= comeplte_title.lower().replace(' ','-')
        new_slud_reqex= re.sub(r'[^a-z0-9]+', '-', new_slug.lower()).strip('-')
        item= dict()
        item['url']=response.url
        item['Title']= comeplte_title
        slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
        item['URL handle']= new_slud_reqex
        item['Description']= "\n".join(response.xpath('//div[@class="detailed-description-title"]//p//text()').getall())
        item['Vendor']=brand_name
        item['Product category']='Apparel & Accessories > Jewelry > Watches'
        item['Type']=''
        item['Tags']=''
        item['Published on online store']='TRUE'
        item['Status']='active'
        item['SKU']=ref
        item['Barcode']=''
        item['Option1 name'] = ''
        item['Option1 value'] = ''
        item['Option2 name'] = ''
        item['Option2 value'] = ''
        item['Option3 name'] = ''
        item['Option3 value'] = ''
        item['Price']= price
        item['Price / International']=''
        item['Compare-at price']=''
        item['Compare-at price / International']=''
        item['Cost per item']=''
        item['Charge tax']='TRUE'
        item['Tax code']=''
        item['Inventory tracker']=''
        item['Inventory quantity']=''
        item['Continue selling when out of stock']='deny'
        item['Weight value (grams)']=''
        item['Weight unit for display']=''
        item['Requires shipping']='TRUE'
        item['Fulfillment service']='manual'
        item['Product image URL']=images_list.pop(random.randrange(len(images_list))) if images_list else ''
        item['Image position']=''
        item['Image alt text']=''
        item['Variant image URL']=''
        item['Gift card']='FALSE'
        item['SEO title']=''
        item['SEO description']=''
        item['Google Shopping / Google product category']=''
        item['Google Shopping / Gender']=''
        item['Google Shopping / Age group']=''
        item['Google Shopping / MPN']=''
        item['Google Shopping / AdWords Grouping']=''
        item['Google Shopping / AdWords labels']=''
        item['Google Shopping / Condition']=''
        item['Google Shopping / Custom product']='FALSE'
        item['Google Shopping / Custom label 0']=''
        item['Google Shopping / Custom label 1']=''
        item['Google Shopping / Custom label 2']=''
        item['Google Shopping / Custom label 3']=''
        item['Google Shopping / Custom label 4']=''
        item['Brand']= brand_name
        item['title']=product_id
        images= response.xpath("//div[@id='thumbnail-slider']//a[contains(@class,'image-thumbnail-box')]/@href").getall()
        item['image_urls'] = images if images else []
        yield item

        for remaining_image in images_list:
            empty_item = {key: '' for key in item.keys()}
            empty_item['URL handle'] = new_slud_reqex
            empty_item['Product image URL'] = remaining_image
            yield empty_item


