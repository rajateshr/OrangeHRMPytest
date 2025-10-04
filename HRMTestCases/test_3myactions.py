import pytest


from Pages.actions_page import ActionsPage


@pytest.mark.usefixtures("setup_browser")
@pytest.mark.order(2)
class Test_MyActions:

    def test_myactions(self,setup_browser):
        actions_page = ActionsPage(setup_browser)
        actions_page.click_cand_interview()