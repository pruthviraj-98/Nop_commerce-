import time

from selenium.common import NoSuchElementException

from PageObjects.Add_Customer import Add_Customer
from PageObjects.Login import Login


class Test_Add_Customer:


    def test_add_Customer(self,setup):
        self.driver = setup
        self.lp = Login(self.driver)
        self.lp.Enter_Email("admin@yourstore.com")
        self.lp.Enter_Password("admin")
        self.lp.Click_On_Submit()
        time.sleep(25)


        try:
            self.AC = Add_Customer(self.driver)
            assert True
        except NoSuchElementException:
            assert False

        self.AC.click_on_Customer()
        self.AC.click_On_Customer1()
        self.AC.Enter_Email("pruthvi82@gmail.com")
        self.AC.Enter_First_Name("pruthviraj")
        self.AC.Enter_LastName("Deokate")
        self.AC.Enter_Date_Of_month(3)
        self.AC.Enter_Day(2)
        self.AC.Enter_Registration_date_form("26/12/2024")
        self.AC.Enter_Registration_date_to("27/12/2024")
