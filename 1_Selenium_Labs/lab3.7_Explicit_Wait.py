# first import By, explicit_condition and WebDriverWait then use explicit wait with conditions
# there are 2 drawbacks of implicit wait
# 1st when we entered max value 30 seconds, if chckbox appear in 35 or 40 seconds it will fail
# 2nd when we upload a file, and we also have to check box if we use implicit or time.sleep selenium will not know if the file is still uploading or completed
# it will just check the box when set time is reached
# that is why we use explicit, to tell seleium the file is still uploading


# Note: Selenium script starts when chrome tab is finished loading, then it goes to 2nd line after driver.get

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(r"file:///C:Users\ali01\Downloads\SQA\PythonCodes\Selenium Automation\implicit_wait.html")

''''Old way
WebDriverWait(driver, 10).until((expected_conditions.element_to_be_clickable((By.XPATH, "//div[@id= 'q']/input[1]"))))
driver.find_element(By.XPATH, "//div[@id= 'q']/input[1]").click()
'''

element = WebDriverWait(driver, 10).until((expected_conditions.element_to_be_clickable((By.XPATH, "//div[@id= 'q']/input[1]"))))
element.click()

# now i am attaching another site here because it is the same topic
# i will add time for it to be easier to understand

time.sleep(3)


driver.get(r"file:///C:\Users\ali01\Downloads\SQA\PythonCodes\Selenium Automation\explicit_wait.html")
driver.find_element(By.XPATH, "//button[@id= 'populate-btn']").click()
WebDriverWait(driver, 10).until(expected_conditions.text_to_be_present_in_element((By.XPATH, "//span[@id= 'h2']"), "Selenium Webdriver"))
# if the text 'Selenium Webdriver' appears within 10 secinds, it will pass or else fail
print("Text changed successfully:", driver.find_element(By.XPATH, "//span[@id= 'h2']").text)

# we use 'until_not' for negative test cases i-e reverse