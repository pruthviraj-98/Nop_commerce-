

class Test_pagetitile:


    def test_pagetitile001(self,setup):
        self.driver = setup


        if self.driver.title == "Your store. Login":
            print("Test case 001 is passed")
            assert True

        else:
            print("Test case 001 is Failed")
            assert False