import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from pageobjects.login import LoginPage
from utilities.read_config import ReadConfig
from utilities.customlog import LogGen
from utilities import ExcelUtil
import time
class Test_Login_02_Dtt:
    path =".\\testdata\\Logindata.xlsx"
    @pytest.mark.regression

    def test_login_dtt(self,setup):
        logger= LogGen.loggen()
        logger.info("*********Test_Login_02_Dtt Execution Started **************" )
        logger.info("********* Inside test_login ****************" )
        lo=LoginPage(setup)
        time.sleep(3)
        rows=ExcelUtil.excelrows(self.path,"Sheet12")
        print("Number of rows in", rows)
        result_list=[]
        for r in range(2,rows+1):
            print(ExcelUtil.excelreaddata(self.path,"Sheet12",r,1),"    ",ExcelUtil.excelreaddata(self.path,"Sheet12",r,2))
            lo.set_email(ExcelUtil.excelreaddata(self.path,"Sheet12",r,1))
            lo.set_password(ExcelUtil.excelreaddata(self.path,"Sheet12",r,2))
            exp_result=ExcelUtil.excelreaddata(self.path,"Sheet12",r,3)
            lo.click_login()
            time.sleep(3)
            if setup.title == "OrangeHRM":
                if exp_result == "Pass":
                    logger.info("******Title and expected result matched - Passed")
                    lo.click_logout()
                    time.sleep(3)
                    result_list.append("Pass")
                else:
                    logger.info("******Title match and expected result matched - Failed")
                    time.sleep(3)
                    result_list.append("Pass")
            
        if "Fail" in result_list:
            assert "False"
            logger.info("Test Case Failed")
        else:
            assert True
            logger.info("Test Case Passed")

        logger.info("*************Test case Ended **************")

        
