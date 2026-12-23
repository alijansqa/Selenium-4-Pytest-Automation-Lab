# 4th way
# more than 2 variables
# suppose we have many test case i-e login
# when one test case has correct assert condition and other assert condition changes

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


class Testlogin:

    @pytest.mark.parametrize("username, password, condition", [("Admin", "admin123", "positive"), ("Admin", "admin1234", "negative"), ("dmin", "dmin124", "negative")])
    def test_1(self, username, password, condition):

        c_o = Options()
        c_o.add_experimental_option("detach", True)

        driver = webdriver.Chrome(options=c_o)
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        driver.implicitly_wait(20)

        driver.find_element(By.XPATH, "//input[@name='username']").send_keys(username)
        driver.find_element(By.XPATH, "//input[@name='password']").send_keys(password)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        if condition == "positive":
            if "at" in driver.find_element(By.XPATH, "//p[normalize-space()='Time at Work']").text:
                assert True
            else:
                assert False

        elif condition == "negative":
            if 'Invalid credentials' in driver.find_element(By.XPATH, "//p[@class='oxd-text oxd-text--p oxd-alert-content-text']").text:
                assert True
            else:
                assert False



# now we will not need the below code/test case
# Negative Test Case
#     def test_002(self):
#
#         lg = Login(self.driver)
#         lg.input_username('Admin')
#         lg.input_password('admin1234')
#         lg.click_button()
#
#         if 'Invalid credentials' in lg.invalid_msg():
#             assert True
#         else:
#             assert False
#
#
# Negative Test Case
#     def test_003(self):
#
#         lg = Login(self.driver)
#         lg.input_username('Aadmin')
#         lg.input_password('admin123')
#         lg.click_button()
#
#         if 'Invalid credentials' in lg.invalid_msg():
#             assert True
#         else:
#             assert False
#
#
#  Negative Test Case for screenshot if fails
#
#     def test_004(self):
#
#         log = self.getlogs()
#         db = dashboard(self.driver)
#         lg = Login(self.driver)
#         lg.input_username('Aadmin')
#         lg.input_password('admin12223')
#         lg.click_button()
#
#
#         try:
#             assert "at" in db.time_msg()
#             log.info("test case passed")
#         except Exception:
#             self.driver.save_screenshot(r'C:\Users\ali01\Downloads\SeleniumPytestFramework\OrangeHRM\Screenshots\testfail.png')  # to generate ss
#             log.critical("test case failed")
#             raise




