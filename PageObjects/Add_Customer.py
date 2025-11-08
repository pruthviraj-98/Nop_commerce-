from tkinter.tix import Select

from selenium.webdriver.common.by import By


class Add_Customer:


    Click_On_Customer_XPATH=(By.XPATH,"//a[@href='#']//p[contains(text(),'Customers')]")
    click_On_Customer1_XPATH=(By.XPATH,"//a[@href='/Admin/Customer/List']")
    Enter_Email_XPATH=(By.XPATH,"//input[@id='SearchEmail']")
    Enter_First_Name_XPATH=(By.XPATH,"//input[@id='SearchFirstName']")
    Enter_Last_Name_XPATH=(By.XPATH,"//input[@id='SearchLastName']")
    Enter_Data_of_month_XPATH=(By.XPATH,"//select[@id='SearchMonthOfBirth']")
    Enter_Date_Of_Birth_XPATH=(By.XPATH,"//select[@id='SearchDayOfBirth']")
    Enter_Registraion_Date_Form_XPATH=(By.XPATH,"//input[@id='SearchRegistrationDateFrom']")
    Enter_Registraion_Dateto_XPATH=(By.XPATH,"//input[@id='SearchRegistrationDateTo']")




    def __init__(self,driver):
        self.driver = driver


    def click_on_Customer(self):
        self.driver.find_element(*Add_Customer.Click_On_Customer_XPATH).click()

    def click_On_Customer1(self):
        self.driver.find_element(*Add_Customer.click_On_Customer1_XPATH).click()


    def Enter_Email(self,Email):
        self.driver.find_element(*Add_Customer.Enter_Email_XPATH).send_keys()


    def Enter_First_Name(self,FirstName):
        self.driver.find_element(*Add_Customer.Enter_First_Name_XPATH).send_keys(FirstName)


    def Enter_LastName(self,LastName):
        self.driver.find_element(*Add_Customer.Enter_Last_Name_XPATH).send_keys(LastName)


    def Enter_Date_Of_month(self,month):
        Select(self.driver.find_element(*Add_Customer.Enter_Data_of_month_XPATH).select_by_index(month))



    def Enter_Day(self,day):
        Select(self.driver.find_element(*Add_Customer.Enter_Date_Of_Birth_XPATH).select_by_index(day))

    def Enter_Registration_date_form(self,date):
        self.driver.find_element(*Add_Customer.Enter_Registraion_Date_Form_XPATH).send_keys(date)

    def Enter_Registration_date_to(self,date):
        self.driver.find_element(*Add_Customer.Enter_Registraion_Dateto_XPATH).send_keys(date)



