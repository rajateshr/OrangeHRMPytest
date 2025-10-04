import time

from selenium.webdriver.common.by import By
import pytest

import TestData.QuickLaunchTestData


class QuickLaunchPage:
    quick_launch_icons = (By.XPATH, "//button[@class='oxd-icon-button orangehrm-quick-launch-icon']")
    quick_launch_icon_names = (By.XPATH, "//div[@class='orangehrm-quick-launch-heading']/p")
    zero_leave_balance = (By.XPATH, "//p[@class='oxd-text oxd-text--p orangehrm-leave-balance-text']")

    def __init__(self, driver):
        self.driver = driver

    def quick_launch_iconscount(self):
        try:
            assert str(len(self.driver.find_elements(*self.quick_launch_icons)))=="6"
            print(f"✅ Correct counts of icons {len(self.driver.find_elements(*self.quick_launch_icons))} for the  is showing in dashboard page ")
        except AssertionError:
            pytest.fail("❌ InCorrect counts of icons "+str(len(self.driver.find_elements(*self.quick_launch_icons)))+ "is showing in dashboard page ", pytrace=True)

    def quick_launch_iconnames(self):

        quicklicons=TestData.QuickLaunchTestData.quicklaunchicons
        accquicklaunicons=self.driver.find_elements(*self.quick_launch_icon_names)
        for i in range(0,len(quicklicons)):
            try:
                assert accquicklaunicons[i].text==quicklicons[i]
                print(f"✅ Correct expected quick launch name {accquicklaunicons[i].text} is equal to {quicklicons[i]}")
            except AssertionError:
                pytest.fail("❌ Correct expected menu name "+accquicklaunicons[i].text+" is not equal to "+quicklicons[i], pytrace=True)

    def verify_assign_leave(self):
        try:
            actquickicons = self.driver.find_elements(*self.quick_launch_icons)
            found = False

            for actquicki in actquickicons:
                if actquicki.get_attribute("title") == "Assign Leave":
                    print(f"✅ Correct expected quick launch name {actquicki.get_attribute('title')} is showing")
                    actquicki.click()
                    found = True
                    time.sleep(3)
                    break  # stop after clicking

            if not found:
                pytest.fail("❌ The 'Assign Leave' quick launch is not showing", pytrace=True)

            try:
                assert self.driver.current_url == "https://opensource-demo.orangehrmlive.com/web/index.php/leave/assignLeave"
                assert self.driver.find_element(*self.zero_leave_balance).text == "0.00 Day(s)"
                print(f"✅ Correct expected url {self.driver.current_url} and correct leave balance {self.driver.find_element(*self.zero_leave_balance).text}")

            except AssertionError:
                    pytest.fail(
                        f"❌ Incorrect expected url {self.driver.current_url} or incorrect leave balance {self.driver.find_element(self.zero_leave_balance).text}"
                    )

        except Exception:
            pytest.fail("❌ Unexpected error while verifying 'Assign Leave' quick launch", pytrace=True)


