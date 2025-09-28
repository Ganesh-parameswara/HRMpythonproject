
import pytest
from configtest import *
from HRMpages.loginpage import login_Page




@pytest.mark.usefixtures("browser_setup")

class Test_Login:



     def setup_class(self):
         self.driver.get(BaseUrl)
         self.Login_page = login_Page(self.driver)

     def test_valid_login(self):
         self.Login_page.login(username,password)

     def test_valid_login2(self):
         self.Login_page.login(username, password)

     def teardown_class(self):
         self.driver.quit()
