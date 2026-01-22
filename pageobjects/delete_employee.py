from selenium.webdriver.common.by import By
from utilities.waitelements import WaitHelper

class deleteEmployee:
    bttn_delete_empl=(By.XPATH, "(//button[contains(@class,'oxd-table-cell-action-space')])[2]")
    bttn_confirm_delete=(By.XPATH,"//button[normalize-space()='Yes, Delete']")
    txt_search_result=(By.XPATH,"//span[@class='oxd-text oxd-text--span']")

    def __init__(self,driver):
        self.driver = driver
        self.wait =WaitHelper(driver)
    
    def click_delete_bttn(self):
        self.wait.elementToBeClickable(self.bttn_delete_empl).click()

    def click_confirm_delete(self):
        self.wait.elementToBeClickable(self.bttn_confirm_delete).click()

    def get_search_result(self):
        return self.wait.elementToBeVisible(self.txt_search_result).text