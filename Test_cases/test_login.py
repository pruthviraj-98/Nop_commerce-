import time

from PageObjects.Login import Login


class Test_login:


    def test_login002(self,setup):
        self.driver = setup
        self.lp = Login(self.driver)
        self.lp.Enter_Email("admin@yourstore.com")
        self.lp.Enter_Password("admin")
        self.lp.Click_On_Submit()

        if self.driver.title == "Dashboard / nopCommerce administration":
            self.lp.click_On_Logout()
            assert True

        else:
            assert False
