from selenium.webdriver.common.by import By
from utilities.waitelements import WaitHelper

class reset_search:
    bttn_reset=(By.XPATH,"//button[normalize-space()='Reset']")
    
    def __init__(self,driver):
        self.driver= driver
        self.wait= WaitHelper(driver)
    def click_reset_bttn(self):
        self.wait.elementToBeClickable(self.bttn_reset).click()