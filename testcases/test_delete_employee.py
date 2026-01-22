from pageobjects.login import LoginPage
from pageobjects.searchemployee import searchEmployee
from pageobjects.addemployee import addEmployee
from pageobjects.delete_employee import deleteEmployee
# from pageobjects.edit_employee import editEmployee
import time
from utilities.read_config import ReadConfig
from utilities.customlog import LogGen 
import pytest

class Test_deleteEmployee_06:
    @pytest.mark.regression

    def test_deleteemplyeedetails(self,setup):
        self.driver=setup
        login=LoginPage(self.driver)
        addempl=addEmployee(self.driver)
        search=searchEmployee(self.driver)
        delete=deleteEmployee(self.driver)
        # edit_empl=editEmployee(self.driver)
        logger=LogGen.loggen()
        logger.info("Execution started Test_deleteEmployee_06")
        logger.info("Login started")
        login.set_email(ReadConfig.get_email())
        login.set_password(ReadConfig.get_password())
        login.click_login()
        logger.info("Login Passed")
        logger.info("Search started")
        addempl.click_pip_menu()
        search.get_name("erin")
        search.click_search_bttn()
        status=search.check_result()
        if status == 'No Records Found':
            logger.info("Search record not found")
            assert False
        else:
            delete.click_delete_bttn()
            delete.click_confirm_delete()
            search.click_search_bttn()
            result=delete.get_search_result()
            if result == "No Records Found":
                logger.info("Delete Successful")
                logger.info("Test case Passed")
                logger.info("Test case Test_DeleteEmployee_06 passed")
                assert True
            else:
                logger.info("Test case Failed")
                logger.info("Test case Test_deleteEmployee_06 Failed")
                self.driver.save_screenshot(".//screenshots//delete_employee.png")
                assert False   
        