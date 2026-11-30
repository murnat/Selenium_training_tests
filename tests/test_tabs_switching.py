import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestTabsSwitching(unittest.TestCase):
    URL = 'https://the-internet.herokuapp.com/windows'

    def setUp(self):
        self.driver = webdriver.Chrome()

        # Try opening the URL, close the window properly if there are exceptions
        try:
            self.driver.get(self.URL)
        except Exception:
            self.driver.quit()
            raise

    def tearDown(self):
        self.driver.quit()

    def test_new_tabs_opening(self):
        # Confirm the text is displayed
        expected_text = 'Opening a new window'
        actual_text = self.driver.find_element(By.CSS_SELECTOR, '.example h3').text.strip()
        self.assertEqual(expected_text, actual_text)

        # Remember the handle of the main tab
        main_tab = self.driver.current_window_handle

        # Find a link and click on it
        self.driver.find_element(By.CSS_SELECTOR, '#content a').click()

        # Confirm a new tab is open
        is_two_tabs = WebDriverWait(self.driver, 5).until(EC.number_of_windows_to_be(2))
        self.assertTrue(is_two_tabs)

        # Switch to a new tab and confirm it has text
        # Find new tab avoiding accessing by index (driver.window_handles[1]) cause it's not safe when there are multiple tabs
        new_tab = (set(self.driver.window_handles) - {main_tab}).pop()
        self.driver.switch_to.window(new_tab)
        expected_text2 = 'New Window'
        actual_text2 = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.example h3'))).text.strip()
        self.assertEqual(expected_text2, actual_text2)

        # Close the second tab
        self.driver.close()

        # Switch back to the first tab
        self.driver.switch_to.window(main_tab)

        # Confirm the same text is displayed
        actual_text = self.driver.find_element(By.CSS_SELECTOR, '.example h3').text.strip()
        self.assertEqual(expected_text, actual_text)


if __name__ == '__main__':
    unittest.main()
