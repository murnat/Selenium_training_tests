
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class TestLogin(unittest.TestCase):
    URL = 'https://the-internet.herokuapp.com/login'
    USERNAME = 'tomsmith'
    PASSWORD = 'SuperSecretPassword!'
    INVALID_PASSWORD = 'WrongPassword'

    def setUp(self):
        self.driver = webdriver.Chrome()

        # Try opening the URL, close the window properly if there are exceptions
        try:
            self.driver.get(self.URL)
            # Find fields needed in all tests
            self.username_field = self.driver.find_element(By.ID, 'username')
            self.password_field = self.driver.find_element(By.ID, 'password')
            self.login_button = self.driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
        except Exception:
            self.driver.quit()
            raise

    def test_successful_login(self):
        # Send valid creds
        self.username_field.send_keys(self.USERNAME)
        self.password_field.send_keys(self.PASSWORD)
        self.login_button.click()

        # Confirm user is redirected to the correct URL and login text is displayed
        WebDriverWait(self.driver, 10).until(EC.url_contains('/secure'))
        text = self.driver.find_element(By.XPATH, f"//*[normalize-space(.)='Logged in as {self.USERNAME}']").text
        self.assertEqual(f'Logged in as {self.USERNAME}', text)

    def test_unsuccessful_login(self):
        # Send invalid creds
        self.username_field.send_keys(self.USERNAME)
        self.password_field.send_keys(self.INVALID_PASSWORD)
        self.login_button.click()

        # Confirm user is NOT redirected and stays on the same page and error login message is displayed
        alert = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.ID, 'flash')))
        self.assertIn('Your password is invalid!', alert.text)
        self.assertIn('/login', self.driver.current_url)

    def tearDown(self):
        self.driver.quit()


if __name__ == '__main__':
    unittest.main()
