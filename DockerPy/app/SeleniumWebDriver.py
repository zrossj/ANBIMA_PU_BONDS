from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import logging
from dotenv import load_dotenv
import time
import os


log = logging.getLogger(__name__)
log.info("method called\n")

load_dotenv()



# This class will execute selenium and get data for bs4; 
class SeleniumWebDriver:

    def __init__(self):

        try:
            self.selenium_path = os.getenv('selenium_path')
            service = Service(self.selenium_path)
            self.driver=webdriver.Firefox(service = service)        
            self.driver.maximize_window()
        
        except Exception as e:
            log.exception(f"selenium failed to start session: {str(e)}")
        



    def _get_webpage_data_(self, link: str) -> str:
        
        self.driver.get(link)
        iframe = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'body > div.container.content-full > div > main > div > p > iframe'))
        )
        self.driver.switch_to.frame(iframe)

        ## Getting data-base in form field; 
        reference_date = self.driver.find_element(By.CSS_SELECTOR, '.form_data').get_attribute('value')

        ### 1. click search button to load data from last available date; 
        search_btn = 'body > table:nth-child(3) > tbody:nth-child(1) > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > table:nth-child(1) > tbody:nth-child(1) > tr:nth-child(2) > td:nth-child(1) > div:nth-child(1) > form:nth-child(8) > div:nth-child(2) > table:nth-child(5) > tbody:nth-child(1) > tr:nth-child(1) > td:nth-child(1) > img:nth-child(1)'
        try: 
            button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, search_btn))
            )
            button.click()

        except Exception as e:
            return e
        
        time.sleep(2)
        page_source_1 = self.driver.page_source

        ### NTN-B PRICES; 
        css_selector = 'a.linkinterno:nth-child(3)'
        
        try:
            ntn_obj = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, css_selector))
            )
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", ntn_obj)
            time.sleep(2)
            
            ntn_obj.click()

        except Exception as e:
            return f'error: {str(e)}'
        time.sleep(2)
        page_source_2 = self.driver.page_source

        ### LFT PRICES 
        css_selector = 'body > table > tbody > tr > td > div > center > table > tbody > tr > td > a:nth-child(3)'

        try:
            lft_obj = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, css_selector))
            )
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", lft_obj)
            time.sleep(2)
            
            lft_obj.click()

        except Exception as e:
            return f'error: {str(e)}'
        time.sleep(2)
        page_source_3 = self.driver.page_source
        
        return {'page_source': page_source_1 + page_source_2 + page_source_3,
                'reference_date': reference_date}




    def get_data_tables(self, link: str) -> list:


        self.page_source_database = self._get_webpage_data_(link)
        log.info("look\n", self.page_source_database)
        assert isinstance(self.page_source_database, dict), "get_webpage_data failed"
        
        self.reference_date = self.page_source_database['reference_date']
        self.soup = BeautifulSoup(self.page_source_database['page_source'], 'html.parser')

        self.tables = self.soup.find_all('table') # for not duplicating data; more tables were found

        return {'tables': self.tables, 'reference_date': self.reference_date}
    

    def quit_driver(self):
        self.driver.quit()