import unittest
from tests.base_test import BaseTest

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestActionChainsMore(BaseTest):
    URL = 'https://www.selenium.dev/selenium/web/mouse_interaction.html'
    FIELD_LOCATOR = (By.ID, 'clickable')

    def setUp(self):
        super().setUp()

        # Try opening the URL, close the window properly if there are exceptions
        try:
            self.driver.get(self.URL)
        except Exception:
            self.driver.quit()
            raise

    def test_double_click(self):
        # Find the field
        field_to_click = self.driver.find_element(*self.FIELD_LOCATOR)

        # Double-click the field
        ActionChains(self.driver).double_click(field_to_click).perform()

        # Confirm expected text
        expected_text = 'double-clicked'
        actual_text = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.ID, 'click-status'))).text.strip()
        self.assertEqual(expected_text, actual_text)

    def test_context_click(self):
        # Find the field
        field_to_click = self.driver.find_element(*self.FIELD_LOCATOR)

        # Context-click the field
        ActionChains(self.driver).context_click(field_to_click).perform()

        # Confirm expected text
        expected_text = 'context-clicked'
        actual_text = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.ID, 'click-status'))).text.strip()
        self.assertEqual(expected_text, actual_text)

    def test_drag_and_drop(self):
        # Find draggable and droppable objects
        draggable_object = self.driver.find_element(By.ID, 'draggable')
        droppable_object = self.driver.find_element(By.ID, 'droppable')

        # Drag and drop a draggable object
        ActionChains(self.driver).drag_and_drop(draggable_object, droppable_object).perform()

        # Uncomment this if the first drag-and-drop method doesn't work
        #ActionChains(self.driver).click_and_hold(draggable_object).move_to_element(droppable_object).release().perform()

        # Confirm expected text
        expected_text = 'dropped'
        actual_text = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.ID, 'drop-status'))).text.strip()
        self.assertEqual(expected_text, actual_text)


if __name__ == '__main__':
    unittest.main()