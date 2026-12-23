# driver.switch_to.frames['x']
# x can be id value, class value, name value, or driver.find_element things also
# frames means a separate section in a window
# to find frame, check html code. it's tagname will be iframe
# also selectorshub can show iframe mentioned
# we can not handle frame with normal driver, bc it handles normal elements. it can not handle what is in the frame

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


c_o = Options()
c_o.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= c_o)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.implicitly_wait(10)

driver.switch_to.frame(driver.find_element(By.XPATH, "//iframe[@id='courses-iframe']"))

driver.find_element(By.XPATH, "//a[@href= 'consulting']").click()

# now if we want to access normal elements we will have to switch driver to main

# Manual way
# driver.switch_to.window(driver.window_handles[0])
# driver.find_element(By.XPATH, "//a[@id='opentab']").click()

# Cleaner way
driver.switch_to.default_content()
driver.find_element(By.XPATH, "//a[@id='opentab']").click()







