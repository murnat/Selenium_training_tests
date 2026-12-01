import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class BaseTest(unittest.TestCase):
    def setUp(self):
        # Options to run tests in background
        options = Options()
        #options.add_argument("--headless=new") # comment ths to turn off background run
        options.add_argument("--window-size=1920,1080")
        self.driver = webdriver.Chrome(options=options)

    def tearDown(self):
        self.driver.quit()