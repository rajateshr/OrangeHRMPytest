import time

from selenium.webdriver.common.by import By
import pytest

import TestData.DashboardTestData


class DashboardPage:
    dash_username = (By.XPATH, "//p[@class='oxd-userdropdown-name']")
    left_menu = (By.XPATH, "//p[@class='oxd-userdropdown-name']")
    menunames = (By.XPATH, "//a[contains(@class,'oxd-main-menu-item')]/span")
    searchbar=(By.XPATH,"//input[@placeholder='Search']")
    upgradebutton=(By.XPATH,"//button[normalize-space()='Upgrade']//*[name()='svg']")
    accountoption=(By.XPATH,"//ul[@class='oxd-dropdown-menu']/li/a")

    def __init__(self, driver):
        self.driver = driver

    def user_name_dash(self):
        time.sleep(5)
        try:
            assert self.driver.find_element(*self.dash_username).text=="manda user"
            print(f"✅ Correct username is showing in dashboard page {self.driver.find_element(*self.dash_username).text}")
        except AssertionError:
            pytest.fail("❌ Correct username is not showing in dashboard page "+self.driver.find_element(*self.dash_username).text, pytrace=True)

    def verify_left_menus(self):
        time.sleep(5)
        menunames1=self.driver.find_elements(*self.menunames)
        expectedmenus=TestData.DashboardTestData.leftmenus
        for i in range(0,len(expectedmenus)):
            try:
                assert menunames1[i].text==expectedmenus[i]
                print(f"✅ Correct expected menu name {expectedmenus[i]} is equal to {menunames1[i].text}")
            except Exception:
                pytest.fail("❌ Correct expected menu name "+expectedmenus[i]+" is not equal to "+menunames1[i].text, pytrace=True)

    def verify_four_options(self):
        self.driver.find_element(*self.left_menu).click()
        time.sleep(4)
        actaccmenus=self.driver.find_elements(*self.accountoption)
        expectedacc = TestData.DashboardTestData.accountmenus
        for i in range(0,len(expectedacc)):
            try:
                assert actaccmenus[i].text==expectedacc[i]
                print(f"✅ Correct expected menu name {expectedacc[i]} is equal to {actaccmenus[i].text}")
            except Exception:
                pytest.fail("❌ Correct expected menu name "+expectedacc[i]+" is not equal to "+actaccmenus[i].text, pytrace=True)

    def verify_upgrade_page(self):
        self.driver.find_element(*self.upgradebutton).click()

        parent_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles

        # Switch to the new window (exclude parent)
        for window in all_windows:
            if window != parent_window:
                self.driver.switch_to.window(window)
                # Assert URL
                actual_url = self.driver.current_url
                expected_url = "https://orangehrm.com/open-source/upgrade-to-advanced"
                if actual_url == expected_url:
                    print(f"✅ Correct URL: {actual_url}")
                else:
                    pytest.fail(f"❌ Incorrect URL: {actual_url}", pytrace=True)

                # Close child window
                self.driver.close()

        # Switch back to parent
        self.driver.switch_to.window(parent_window)

