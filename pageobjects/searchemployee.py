from selenium.webdriver.common.by import By
from utilities.waitelements import WaitHelper
class searchEmployee:
    link_text_menu_empl_list=(By.LINK_TEXT,"Employee List")
    txt_Empl_name=(By.XPATH,"//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[1]/div/div[2]/div/div/input")
    bttn_search=(By.XPATH,"//button[normalize-space()='Search']")
    txt_result=(By.XPATH,"//*[@id='app']/div[1]/div[2]/div[2]/div/div[2]/div[2]/div/span")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WaitHelper(driver)
    
    def get_name(self,name):
        self.wait.elementToBeVisible(self.txt_Empl_name).clear()
        self.wait.elementToBeVisible(self.txt_Empl_name).send_keys(name)

    def click_menue_empl_list(self):
        self.wait.elementToBeClickable(self.link_text_menu_empl_list).click()

    def click_search_bttn(self):
        self.wait.elementToBeClickable(self.bttn_search).click()

    def check_result(self):
        result=self.wait.elementToBeVisible(self.txt_result).text
        return result

    
