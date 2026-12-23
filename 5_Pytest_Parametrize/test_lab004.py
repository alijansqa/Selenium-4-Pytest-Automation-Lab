# Data-driven testing with excel

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from utility_script_for_lab004 import ExcelMethods
sheet_name = "test_data"

class Testlogin:

    @pytest.mark.parametrize("s_no, username, password, condition", ExcelMethods(sheet_name).get_parametrize_list())
    def test_1(self, s_no, username, password, condition):

        c_o = Options()
        c_o.add_experimental_option("detach", True)

        driver = webdriver.Chrome(options=c_o)
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        driver.implicitly_wait(20)

        driver.find_element(By.XPATH, "//input[@name='username']").send_keys(username)
        driver.find_element(By.XPATH, "//input[@name='password']").send_keys(password)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        status = False
        if condition == "positive":
            if "at" in driver.find_element(By.XPATH, "//p[normalize-space()='Time at Work']").text:
                status = True
            else:
                status = False

        elif condition == "negative":
            if 'Invalid credentials' in driver.find_element(By.XPATH, "//p[@class='oxd-text oxd-text--p oxd-alert-content-text']").text:
                status = True
            else:
                status = False


        ExcelMethods(sheet_name).update_result_in_excel(s_no, status)
        assert status
