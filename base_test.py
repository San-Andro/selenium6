from appium import webdriver
from appium.options.android import UiAutomator2Options


class BaseTest:

    def setup_method(self):
        options = UiAutomator2Options()

        options.platform_name = 'Android'
        options.device_name = 'Android Emulator'
        options.platform_version = '14'
        options.automation_name = 'UiAutomator2'
        options.app = './apps/temu.apk'

        self.driver = webdriver.Remote(
            'http://127.0.0.1:4723',
            options=options
        )

        self.driver.implicitly_wait(10)

    def teardown_method(self):
        self.driver.quit()