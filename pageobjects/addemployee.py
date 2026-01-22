from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from utilities.waitelements import WaitHelper
class addEmployee:
    ########## Elements ##########

    lnk_pip_text = (By.XPATH,"//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[2]/a/span") 
    bttn_add_employee =(By.XPATH,"//button[normalize-space()='Add']")
    txt_first_name=(By.NAME,"firstName")
    txt_last_name= (By.NAME,"lastName")
    txt_emplyee_id=(By.XPATH,"//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div[2]/div[1]/div[2]/div/div/div[2]/input")
    img_empl_photo=(By.XPATH,"//input[@type='file']")
    bttn_save=(By.XPATH,"//button[normalize-space()='Save']")
    hdr_personal_details = (By.XPATH, "//h6[text()='Personal Details']")

    
    ####### Action methods #############
    def __init__(self,driver):
        self.driver=driver
        self.wait=WaitHelper(driver)
    
    def click_pip_menu(self):
        # self.driver.find_element(*self.lnk_pip_text).click()
        self.wait.elementToBeClickable(self.lnk_pip_text).click()

    def click_add_bttn(self):
        # self.driver.find_element(*self.bttn_add_employee).click()
        self.wait.elementToBeClickable(self.bttn_add_employee).click()    

    def set_first_name(self,firstname):
        # self.driver.find_element(*self.txt_first_name).clear()
        # self.driver.find_element(*self.txt_first_name).send_keys(firstname)
        self.wait.elementToBeVisible(self.txt_first_name).clear()
        self.wait.elementToBeVisible(self.txt_first_name).send_keys(firstname)

    def set_last_name(self,lastname):
        self.wait.elementToBeVisible(self.txt_last_name).clear()
        self.wait.elementToBeVisible(self.txt_last_name).send_keys(lastname)

    def set_emplId(self,emplid):
        self.wait.elementToBeVisible(self.txt_emplyee_id).send_keys(Keys.CONTROL, "a")
        self.wait.elementToBeVisible(self.txt_emplyee_id).send_keys(Keys.DELETE)
        self.wait.elementToBeVisible(self.txt_emplyee_id).send_keys(emplid)

    def set_empl_photo(self,path):
        self.driver.find_element(*self.img_empl_photo).send_keys(path)

    def click_save(self):
        self.wait.elementToBeClickable(self.bttn_save).click()
        self.wait.elementToBeVisible(self.hdr_personal_details)
    
    def get_employee_name(self):
         return self.wait.elementToBeVisible(self.lbl_employee_name).text
