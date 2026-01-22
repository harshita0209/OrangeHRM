import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from pageobjects.login import LoginPage
from utilities.read_config import ReadConfig
from utilities.customlog import LogGen

import time
class Test_Login_01:

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_verify_login_page_title(self,setup):
        logger= LogGen.loggen()
        logger.info("********* Execution started for Test case - Test_Login_01 ****************" )
        logger.info("********* Inside test_verify_login_page_title ****************" )
        assert setup.title=="OrangeHRM"
        logger.info("********* Verifying page title - Passed ****************" )

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_login(self,setup):
        logger= LogGen.loggen()
        logger.info("********* Inside test_login ****************" )
        lo=LoginPage(setup)
        lo.set_email(ReadConfig.get_email())
        lo.set_password(ReadConfig.get_password())
        lo.click_login()
        if setup.title=="OrangeHRM":
            assert True
            logger.info("********* Page login - Passed ****************" )
        else:
            logger.error("********* Page login - Failed ****************" )
            setup.save_screenshot(".//screenshots//test_login.png")
            assert False
            
    @pytest.mark.sanity
    def test_logout(self,setup):
        logger=LogGen.loggen()
        logger.info("********* Inside test_logout ****************" )
        lo=LoginPage(setup)
        lo.set_email("Admin")
        lo.set_password("admin123")
        lo.click_login()
        logger.info("********* Page login - Passed ****************" )
        lo.click_logout()
        assert "login" in setup.current_url
        logger.info("********* Page Logout - Passed ****************" )
