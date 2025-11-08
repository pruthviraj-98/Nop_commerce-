import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import presence_of_element_located
from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


class Login:

    Text_Enter_Email_address_XPATH=(By.XPATH,"//input[@id='Email']")
    Text_Enter_Password_XPATH=(By.XPATH,"//input[@id='Password']")
    Text_click_On_Login_Button_XPATH=(By.XPATH,"//button[@type='submit']")
    Text_click_On_Logout_Button_XPATH=(By.XPATH,"//a[normalize-space()='Logout']")



    def __init__(self,driver):
        self.driver = driver
        self.wait= WebDriverWait(self.driver,10,poll_frequency=0.5)


    def Enter_Email(self,Email):
        self.driver.find_element(*Login.Text_Enter_Email_address_XPATH).clear()
        self.driver.find_element(*Login.Text_Enter_Email_address_XPATH).send_keys(Email)


    def Enter_Password(self,Password):
        self.driver.find_element(*Login.Text_Enter_Password_XPATH).clear()
        self.driver.find_element(*Login.Text_Enter_Password_XPATH).send_keys(Password)


    def Click_On_Submit(self):
        self.driver.find_element(*Login.Text_click_On_Login_Button_XPATH).click()


    def click_On_Logout(self):
        time.sleep(15)
        self.wait.until(presence_of_element_located((By.XPATH,"//i[@class='fas fa-cogs']")))
        self.driver.find_element(*Login.Text_click_On_Logout_Button_XPATH).click()



