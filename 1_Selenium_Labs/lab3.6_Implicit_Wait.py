# 2 types in selenium explicit and implicit
# driver.implicitly.wait()
# suppose every 10 seconds checkboxes appear
# our requirement is to tick the 1st and 3rd
# it waits for set duration when trying to locate an element which is immediatly not available
# we have to wait
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(r"file:///C:Users\ali01\Downloads\SQA\PythonCodes\Selenium Automation\implicit_wait.html")
# we will go from parent to child
time.sleep(2)
driver.find_element(By.XPATH, "//div[@id= 'q']/input[1]").click()

time.sleep(21)
driver.find_element(By.XPATH, "//div[@id= 'q']/input[3]").click()


# you saw that there are disadvantages of time.sleep, we have to use it multiple times for everything
# and it is unpredictable, it has no fixed time i-e after refresh
# if something takes 15 seconds we will have to give 16 seconds but
# element was found in 10 seconds, it will still stay paused, script will run late 6 seconds
# time.sleep is python function


# now we give implicit wait of 30 seconds
# implicit and excplicit are selenium waits
# it wont pause but whatever condition was required it will look for it and satisfy it
# we will check it on box 5 and 7 now
# so that you can understand both examples together better
driver.implicitly_wait(30)
driver.find_element(By.XPATH, "//div[@id='q']/input[5]").click()
driver.find_element(By.XPATH, "//div[@id='q']/input[7]").click()

