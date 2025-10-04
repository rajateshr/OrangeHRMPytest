import pytest

from Pages.dashboard_pages import DashboardPage


@pytest.mark.usefixtures("setup_browser")
@pytest.mark.order(2)
class Test_Dashboard:

    def test_dashboard(self,setup_browser):
        dashboard_page = DashboardPage(setup_browser)
        dashboard_page.user_name_dash()

    def test_leftmenus(self,setup_browser):
        dashboard_page = DashboardPage(setup_browser)
        dashboard_page.verify_left_menus()

    def test_fouroptions(self,setup_browser):
        dashboard_page = DashboardPage(setup_browser)
        dashboard_page.verify_four_options()

    def test_upgrade_now(self,setup_browser):
        dashboard_page = DashboardPage(setup_browser)
        dashboard_page.verify_upgrade_page()


