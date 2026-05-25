from base_test import BaseTest


class TestLogin(BaseTest):

    def test_success_login(self):
        login_button = self.driver.find_element("accessibility id", "loginButton")
        login_button.click()

        email_input = self.driver.find_element("accessibility id", "emailInput")
        email_input.send_keys("test@gmail.com")

        password_input = self.driver.find_element("accessibility id", "passwordInput")
        password_input.send_keys("Password123")

        submit_button = self.driver.find_element("accessibility id", "submitLogin")
        submit_button.click()

        profile_screen = self.driver.find_element("accessibility id", "profileScreen")

        assert profile_screen.is_displayed()