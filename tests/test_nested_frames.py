import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By


class TestNestedFrames(unittest.TestCase):
    URL = 'https://the-internet.herokuapp.com/nested_frames'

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

    def test_middle_frame(self):
        # Switch to the top frame and then to the second level frame
        self.driver.switch_to.frame("frame-top")
        self.driver.switch_to.frame("frame-middle")

        # Confirm frame text
        expected_text = 'MIDDLE'
        frame_text = self.driver.find_element(By.ID, 'content').text.strip()
        self.assertEqual(expected_text, frame_text)

        # For practice: switch back to the parent frame ad then to the main content
        # (if there is nothing to do in the parent frame, you can immediately switch to the man content)
        self.driver.switch_to.parent_frame()
        self.driver.switch_to.default_content()

    def test_right_frame(self):
        # Switch to the top frame and then to the second level frame
        self.driver.switch_to.frame("frame-top")
        self.driver.switch_to.frame("frame-right")

        # Confirm frame text
        expected_text = 'RIGHT'
        frame_text = self.driver.find_element(By.TAG_NAME, 'body').text.strip()
        self.assertEqual(expected_text, frame_text)

    def test_bottom_frame(self):
        # Switch to the bottom frame
        self.driver.switch_to.frame("frame-bottom")

        # Confirm frame text
        expected_text = 'BOTTOM'
        frame_text = self.driver.find_element(By.TAG_NAME, 'body').text.strip()
        self.assertEqual(expected_text, frame_text)


if __name__ == '__main__':
    unittest.main()

