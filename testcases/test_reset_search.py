from pageobjects.login import LoginPage
from pageobjects.addemployee import addEmployee
from pageobjects.searchemployee import searchEmployee
from pageobjects.reset_search import reset_search
from utilities.read_config import ReadConfig
import time
import pytest
class Test_reset_search_07:
    @pytest.mark.regression

    def test_reset_search(self,setup):
        self.driver=setup
        login=LoginPage(self.driver)
        addempl=addEmployee(self.driver)
        srch_empl=searchEmployee(self.driver)
        rst_srch=reset_search(self.driver)
        login.set_email(ReadConfig.get_email())
        login.set_password(ReadConfig.get_password())
        login.click_login()
        addempl.click_pip_menu()
        srch_empl.get_name("Emily")
        srch_empl.click_search_bttn()
        rst_srch.click_reset_bttn()
        time.sleep(3)
        srch_empl.get_name("Emily")
        srch_empl.click_search_bttn()
        status= srch_empl.check_result()
        assert 'Record Found' in status
