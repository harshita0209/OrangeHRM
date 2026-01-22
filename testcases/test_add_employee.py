import pytest
from pageobjects.addemployee import addEmployee
from pageobjects.login import LoginPage
from utilities.read_config import ReadConfig

class Test_AddEmployee_03:
    @pytest.mark.regression

    def test_add_employee(self,setup):
        self.driver=setup
        addEmpl=addEmployee(self.driver)
        login=LoginPage(self.driver)
        login.set_email(ReadConfig.get_email())
        login.set_password(ReadConfig.get_password())
        login.click_login()
        addEmpl.click_pip_menu()
        addEmpl.click_add_bttn()
        addEmpl.set_first_name("TestAlex")
        addEmpl.set_last_name("LastAlex")
        addEmpl.set_emplId("10002")
        addEmpl.set_empl_photo("C:\\Users\\harsh\\Downloads\\profile_image.png")
        addEmpl.click_save()
        assert "viewPersonalDetails" in self.driver.current_url