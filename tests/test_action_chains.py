import unittest
from tests.base_test import BaseTest

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestActionChains(BaseTest):
    URL = 'https://the-internet.herokuapp.com/hovers'

    def setUp(self):
        super().setUp()

        # Try opening the URL, close the window properly if there are exceptions
        try:
            self.driver.get(self.URL)
        except Exception:
            self.driver.quit()
            raise

    def test_hovers(self):
        # Confirm usernames are invisible
        elements = self.driver.find_elements(By.CSS_SELECTOR, '.figcaption h5')
        # Make sure exactly 3 elements are located
        self.assertEqual(len(elements), 3)
        # Confirm none of them are displayed
        self.assertFalse(any(el.is_displayed() for el in elements))

        # Hover mouse pointer over the second avatar
        hoverable = self.driver.find_elements(By.CSS_SELECTOR, 'div.figure')
        ActionChains(self.driver).move_to_element(hoverable[1]).perform()

        # Wait for the text to appear
        expected_username = 'name: user2'
        expected_link_text = 'View profile'
        actual_username = WebDriverWait(hoverable[1], 3).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, '.figcaption h5'))
        ).text.strip()
        actual_link_text = hoverable[1].find_element(By.CSS_SELECTOR, '.figcaption a').text.strip()

        # Confirm text and link text are as expected
        self.assertEqual(expected_username, actual_username)
        self.assertEqual(expected_link_text, actual_link_text)

    def test_hover_click(self):
        # Hover mouse pointer over the third avatar and click profile link
        hoverable = self.driver.find_elements(By.CSS_SELECTOR, 'div.figure')
        profile_link = hoverable[2].find_element(By.CSS_SELECTOR, '.figcaption a')
        ActionChains(self.driver).move_to_element(hoverable[2]).perform()
        WebDriverWait(hoverable[2], 5).until(EC.element_to_be_clickable(profile_link)).click()

        # Wait for the page to load
        old_url = self.URL
        WebDriverWait(self.driver, 5).until(EC.url_changes(old_url))

        # Confirm url changes
        expected_url = '/users/3'
        self.assertTrue(self.driver.current_url.endswith(expected_url))


if __name__ == '__main__':
    unittest.main()


