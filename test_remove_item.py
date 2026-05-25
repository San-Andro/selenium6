from base_test import BaseTest
import time


class TestRemoveItem(BaseTest):

    def test_remove_item(self):
        cart_button = self.driver.find_element("accessibility id", "cartButton")
        cart_button.click()

        remove_button = self.driver.find_element("accessibility id", "removeItemButton")
        remove_button.click()

        time.sleep(2)

        empty_cart = self.driver.find_element("accessibility id", "emptyCartMessage")

        assert empty_cart.is_displayed()