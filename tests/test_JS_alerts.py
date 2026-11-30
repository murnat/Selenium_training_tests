import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class TestJavaScriptAlert(unittest.TestCase):
    URL = 'https://the-internet.herokuapp.com/javascript_alerts'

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

    def test_js_alert(self):
        # Find and click the button
        self.driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()

        # Wait for the alert
        alert = WebDriverWait(self.driver, 3).until(EC.alert_is_present())

        # Hit OK
        alert.accept()

        # Confirm the expected text is displayed
        expected_text = 'You successfully clicked an alert'
        actual_text = self.driver.find_element(By.ID, 'result').text.strip()
        self.assertEqual(actual_text, expected_text)

    def test_js_confirm(self):
        # Find and click the button
        self.driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()

        # Wait for the alert
        alert = WebDriverWait(self.driver, 3).until(EC.alert_is_present())

        # Hit Cancel
        alert.dismiss()

        # Confirm the expected text is displayed
        expected_text = 'You clicked: Cancel'
        actual_text = self.driver.find_element(By.ID, 'result').text.strip()
        self.assertEqual(actual_text, expected_text)

    def test_js_prompt(self):
        # Find and click the button
        self.driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()

        # Wait for the alert
        alert = WebDriverWait(self.driver, 3).until(EC.alert_is_present())

        # Send the prompt to the alert
        prompt_text = 'JS Prompt'
        alert.send_keys(prompt_text)

        # Hit OK
        alert.accept()

        # Confirm the expected text is displayed
        expected_text = f'You entered: {prompt_text}'
        actual_text = self.driver.find_element(By.ID, 'result').text.strip()
        self.assertEqual(actual_text, expected_text)


if __name__ == '__main__':
    unittest.main()