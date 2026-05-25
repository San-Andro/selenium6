from base_test import BaseTest


class TestCart(BaseTest):

    def test_add_product_to_cart(self):
        product = self.driver.find_element("accessibility id", "productItem")
        product.click()

        add_button = self.driver.find_element("accessibility id", "addToCartButton")
        add_button.click()

        cart_button = self.driver.find_element("accessibility id", "cartButton")
        cart_button.click()

        cart_item = self.driver.find_element("accessibility id", "cartItem")

        assert cart_item.is_displayed()