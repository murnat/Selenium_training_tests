
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestDynamicControls(unittest.TestCase):
    URL = 'https://the-internet.herokuapp.com/dynamic_controls'

    def setUp(self):
        self.driver = webdriver.Chrome()
        # Try opening the URL, close the window properly if there are exceptions
        try:
            self.driver.get(self.URL)
        except Exception:
            self.driver.quit()
            raise

    def test_checkbox_removal(self):
        # Click checkbox
        checkbox = self.driver.find_element(By.CSS_SELECTOR, '#checkbox input')
        checkbox.click()

        # Click Remove button
        remove_button = self.driver.find_element(By.CSS_SELECTOR, '#checkbox-example button')
        remove_button.click()

        # Confirm checkbox is removed and correct text is displayed
        is_invisible = WebDriverWait(self.driver, 10).until(EC.invisibility_of_element(checkbox))
        expected_message = "It's gone!"
        actual_message = self.driver.find_element(By.CSS_SELECTOR, '#message')
        self.assertEqual(actual_message.text, expected_message)
        self.assertTrue(is_invisible)

    def test_field_enabled(self):
        # Find input filed, confirm it's disabled
        field_input = self.driver.find_element(By.CSS_SELECTOR, '#input-example input')
        self.assertFalse(field_input.is_enabled())

        # Hit enable button, confirm the field is enabled
        self.driver.find_element(By.CSS_SELECTOR, '#input-example button').click()
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#message')))

        # Type text, confirm it's displayed
        input_text = 'Selenium Test'
        field_input.send_keys(input_text)
        current_text = field_input.get_attribute("value")
        self.assertEqual(current_text, input_text)

    def tearDown(self):
        self.driver.quit()

if __name__ == '__main__':
    unittest.main()
