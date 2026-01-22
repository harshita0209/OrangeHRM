from pageobjects.login import LoginPage
from pageobjects.searchemployee import searchEmployee
from pageobjects.addemployee import addEmployee
from pageobjects.edit_employee import editEmployee
import time
from utilities.read_config import ReadConfig
from utilities.customlog import LogGen 
import pytest

class Test_editEmployee_05:
    @pytest.mark.regression

    def test_editemplyeedetails(self,setup):
        self.driver=setup
        login=LoginPage(self.driver)
        addempl=addEmployee(self.driver)
        search=searchEmployee(self.driver)
        edit_empl=editEmployee(self.driver)
        logger=LogGen.loggen()
        logger.info("Execution started Test_editEmployee_05")
        logger.info("Login started")
        login.set_email(ReadConfig.get_email())
        login.set_password(ReadConfig.get_password())
        login.click_login()
        logger.info("Login Passed")
        logger.info("Search started")
        addempl.click_pip_menu()
        search.get_name("Emily")
        search.click_search_bttn()
        logger.info("Search successful")
        logger.info("Edit started")
        edit_empl.click_edit_bttn()
        time.sleep(3)
        edit_empl.set_middle_name("Paris")
        edit_empl.click_save_bttn()
        logger.info("Edit successful")
        updated_name=edit_empl.get_middle_name_value()
        
        if updated_name == "Paris":
            logger.info("Test case Passed")
            logger.info("Test case Test_editEmployee_05 passed")
            assert True
        else:
            logger.info("Test case Failed")
            logger.info("Test case Test_editEmployee_05 Failed")
            self.driver.save_screenshot(".//screenshots//edit employee.png")
            assert False
            
        

