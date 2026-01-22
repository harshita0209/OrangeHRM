from selenium.webdriver.common.by import By
from utilities.waitelements import WaitHelper

class LoginPage:
    ######## Elements #############
    txt_username=(By.NAME,"username")
    txt_password=(By.NAME,"password")
    bttn_login=(By.XPATH,"//button[normalize-space()='Login']")
    lnk_logout=(By.LINK_TEXT,"Logout")
    user_dropdown = (By.CLASS_NAME, "oxd-userdropdown-name")
    logout_link = (By.XPATH, "//a[text()='Logout']")

    ######### Actions ##############
    def __init__(self,driver):
        self.driver=driver
        self.wait=WaitHelper(driver)

    def set_email(self,username):
        self.wait.elementToBeVisible(self.txt_username).clear()
        self.wait.elementToBeVisible(self.txt_username).send_keys(username)

    def set_password(self,password):
        self.wait.elementToBeVisible(self.txt_password).clear()
        self.wait.elementToBeVisible(self.txt_password).send_keys(password)
    
    def click_login(self):
        self.wait.elementToBeClickable(self.bttn_login).click()

    def click_logout(self):
        self.wait.elementToBeClickable(self.user_dropdown).click()
        self.wait.elementToBeClickable(self.logout_link).click()