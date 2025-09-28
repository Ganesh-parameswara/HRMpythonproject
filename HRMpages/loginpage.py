from selenium.webdriver.common.by import By

from HRMhelper.selenium_helper import selenium_helper


class login_Page(selenium_helper):

    email_ele=(By.XPATH,'//Input[@name="username"]')
    password_ele=(By.XPATH,'//Input[@name="password"]')
    login_ele=(By.XPATH,'//button')


    def __init__(self,driver):
        super().__init__(driver)

    def login(self, username, password):
        self.webelement_enter(self.email_ele,username)
        self.webelement_enter(self.password_ele,password)
        self.webelement_click(self.login_ele)


