from pageobjects.searchemployee import searchEmployee
from pageobjects.addemployee import addEmployee
from pageobjects.login import LoginPage
from utilities.read_config import ReadConfig
import time
import pytest
from utilities.customlog import LogGen
class Test_searchEmplyeeName_04:
    @pytest.mark.sanity
    @pytest.mark.regression
    def test_searchempl_name(self,setup):
        logger=LogGen.loggen()
        logger.info("**********Execution started Test_searchEmplyeeName_04**********" )
        self.driver=setup
        logger.info("**********login started ************" )
        login=LoginPage(self.driver)
        addempl=addEmployee(self.driver)
        srchempl=searchEmployee(self.driver)
        login.set_email(ReadConfig.get_email())
        login.set_password(ReadConfig.get_password())
        login.click_login()
        logger.info("**********login Passed ************" )
        addempl.click_pip_menu()
        srchempl.click_menue_empl_list()
        logger.info("**********Search started ************" )
        srchempl.get_name("TestAlex")
        srchempl.click_search_bttn()
        status=srchempl.check_result()
        logger.info("**********Search success ************" )
        print("Result",status)
        assert 'Record Found' in status
        logger.info("**********Execution finished ************" )
        





        