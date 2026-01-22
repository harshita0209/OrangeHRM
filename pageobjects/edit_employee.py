from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from utilities.waitelements import WaitHelper

class editEmployee:
    ############# Elements ############
    link_bttn_edit = (By.XPATH, "(//button[contains(@class,'oxd-table-cell-action-space')])[1]")
    txt_middle_name = (By.NAME,"middleName")
    bttn_save = (By.XPATH,"//form//button[@type='submit' and normalize-space()='Save']")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WaitHelper(driver)

    def click_edit_bttn(self):
        ###### In find element 2 arguments needed so we used *
        # self.driver.find_element(*self.link_bttn_edit).click() 
        ########## In wait one argument needed so pass as it is without *
        self.wait.elementToBeClickable(self.link_bttn_edit).click()
    
    def set_middle_name(self, middle_name):
        element = self.wait.elementToBeVisible(self.txt_middle_name)
        element.click()        # focus on the field
        element.clear()        # clear existing texts
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(middle_name)

    def get_middle_name_value(self):
        result= self.wait.elementToBeVisible(self.txt_middle_name).get_attribute("value")
        return result
    
    def click_save_bttn(self):
        element = self.wait.elementToBeClickable(self.bttn_save)
        self.driver.execute_script("arguments[0].click();", element)
