import time
from selenium.webdriver.common.by import By
import pytest


class ActionsPage:
    interview_candidate = (By.XPATH, "//div[@class='orangehrm-todo-list-item']/p")
    jobtitle= (By.XPATH, "//div[contains(text(),'-- Select --')]")
    jobtitles=(By.XPATH, "//div[@class='oxd-select-wrapper']/div[@class='oxd-select-text oxd-select-text--active']/div[@class='oxd-select-text-input']")


    def __init__(self, driver):
        self.driver = driver

    def click_cand_interview(self):
        try:
            textlinks = self.driver.find_elements(*self.interview_candidate)
            found = False
            for ic in textlinks:
                if ic.text == "(1) Candidate to Interview":
                    print(f"✅ Correct interview candidate (1) Candidate to Interview is showing in My Actions page ")
                    ic.click()
                    found = True
                    time.sleep(3)
                    break

            if not found:
                pytest.fail("❌ The link (1) Candidate to Interview is not visible in the My Actions section")

            # Inner try block for redirection validation
            try:
                expected_url = "https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewCandidates?statusId=4"
                assert self.driver.current_url == expected_url
                print(f"✅ Correct redirection URL '{self.driver.current_url}' is showing on clicking the link ")
            except AssertionError:
                pytest.fail(f"❌ Wrong redirection URL: {self.driver.current_url}")

        except Exception as e:
            pytest.fail(f"❌ Error occurred while handling interview candidate link: {e}")

        self.driver.back()

