import pytest


from Pages.actions_page import ActionsPage
from Pages.quicklaunch_pages import QuickLaunchPage


@pytest.mark.usefixtures("setup_browser")

class Test_QuickLaunch:

    def test_quick_launch_iconscount(self,setup_browser):
        quick_launch = QuickLaunchPage(setup_browser)
        quick_launch.quick_launch_iconscount()

    def test_quick_launch_iconnames(self, setup_browser):
        quick_launch = QuickLaunchPage(setup_browser)
        quick_launch.quick_launch_iconnames()

    def test_verify_assign_leave(self, setup_browser):
        quick_launch = QuickLaunchPage(setup_browser)
        quick_launch.verify_assign_leave()