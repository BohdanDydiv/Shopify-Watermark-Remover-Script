import pyautogui
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import scrapy
import time
from selenium.webdriver.common.by import By
import os
from fake_useragent import UserAgent

class WatchScriptSpider(scrapy.Spider):
    name = "removing_watermark"
    def get_driver(self):

        chrome_options = Options()
        current_directory = os.getcwd()
        chrome_options.add_argument(fr"user-data-dir={current_directory}\User Data")
        chrome_options.add_experimental_option("detach", True)

        path = r'F:\Jobs Work\Gulzarsoft\WebScrapingProjects\Shopify Project\WatchCompany\watchcompany\new_images'
        prefs = {
            "download.default_directory": path,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True,
        }
        chrome_options.add_experimental_option("prefs", prefs)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        return self.driver

                                    # system chrome

    # def get_driver(self):
    #     ua = UserAgent()
    #     chrome_options = webdriver.ChromeOptions()
    #     chrome_options.add_argument(f"user-agent={ua.random}")
    #     chrome_options.add_experimental_option("detach", True)
    #     chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    #     chrome_options.add_experimental_option('useAutomationExtension', False)
    #     chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    #     chrome_options.add_argument("--disable-web-security")
    #     chrome_options.add_argument("--disable-gpu")
    #     chrome_options.add_argument("--disable-dev-shm-usage")
    #     # chrome_options.add_argument(r"--user-data-dir=C:\Users\A..S\AppData\Local\Google\Chrome\User Data")
    #     chrome_options.add_argument(r"--user-data-dir=C:\Users\Jahanzaib\AppData\Local\Google\Chrome\User Data")
    #     chrome_options.add_argument(f"profile-directory=Profile 2")
    #     chrome_options.add_argument("--remote-debugging-pipe")
    #     chrome_options.add_argument("--remote-debugging-pipe")
    #     self.driver = webdriver.Chrome(options=chrome_options)
    #     return self.driver

    def start_requests(self):
        url='https://www.thewatchcompany.com/'
        yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        main_path = "F:/Jobs Work/Gulzarsoft/WebScrapingProjects/Shopify Project/WatchCompany/watchcompany/Image_Folder"
        folders = [name for name in os.listdir(main_path) if os.path.isdir(os.path.join(main_path, name))]

        print(folders)
        driver = self.get_driver()
        main_url = 'https://www.watermarkremover.io/blog/remove-watermark-from-thousands-of-photos'
        driver.get(main_url)
        time.sleep(2)
        login=driver.find_element(By.XPATH,"//a[contains(text(),'Login')]")
        login.click()
        time.sleep(2)
        email= driver.find_element(By.XPATH,'//input[@name="email"]')
        email.send_keys('xxxxxxxxxxx')
        time.sleep(1)
        pasw = driver.find_element(By.XPATH, '//input[@name="password"]')
        pasw.send_keys('xxxxxxxxxxxx')
        time.sleep(1)
        login = driver.find_element(By.XPATH,"//button[contains(text(),'Login')]")
        login.click()
        time.sleep(10)

        for i in folders:
            try:
                driver = self.get_driver()
                main_url = 'https://console.pixelbin.io/organization/10345087/new-playground/watermarkremover?utm_source=watermarkremover&_gl=1*mpdg8o*_ga*NzY0Mzc1NzI4LjE3NDQ2MjY0OTE.*_ga_ZMNMPLXE4P*MTc0NDYyNjQ5MC4xLjAuMTc0NDYyNjQ5MC4wLjAuMA..*_ga_02YNFWTVQ0*MTc0NDYyNjQ5MC4xLjAuMTc0NDYyNjQ5MC42MC4wLjA.&redirectToPixelbinPropertyFlow=true'
                driver.get(main_url)
                time.sleep(5)
                Upload_Images = driver.find_element(By.XPATH, "//button[contains(text(),'Upload Images')]")
                Upload_Images.click()
                time.sleep(1)
                Folders = driver.find_element(By.XPATH, "//div[contains(text(),'Folders')]")
                Folders.click()
                time.sleep(1)
                browsweFolders = driver.find_element(By.XPATH, "//button[contains(text(),'Browse folders')]")
                browsweFolders.click()
                time.sleep(3)
                image_folder=f"F:/Jobs Work/Gulzarsoft/WebScrapingProjects/Shopify Project/WatchCompany/watchcompany/Image_Folder/{i}"
                pyautogui.write(os.path.abspath(image_folder), interval=0.08)
                pyautogui.press("enter")
                time.sleep(1)
                pyautogui.press("tab")
                pyautogui.press("enter")
                time.sleep(2)
                pyautogui.press("tab")
                pyautogui.press("enter")
                time.sleep(1)
                start= driver.find_element(By.XPATH,"//button[contains(text(),'Start')]")
                start.click()
                time.sleep(60)

                download_all = driver.find_element(By.XPATH, "//button[contains(text(),'Download all')]")
                download_all.click()
                time.sleep(8)
                driver.close()
            except Exception as e:
                print(e)
                continue

