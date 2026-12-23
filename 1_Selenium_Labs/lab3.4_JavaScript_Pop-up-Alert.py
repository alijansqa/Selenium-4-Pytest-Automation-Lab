# # we can not handle pop-up by inspecting any pop-up because it is not a part of html code

import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get('https://rahulshettyacademy.com/AutomationPractice/')

# # simple code
# # driver.find_element(By.ID, "name").send_keys('Ali')

driver.find_element(By.XPATH, "//input[@id= 'name']").send_keys('Ali')
time.sleep(1)
driver.find_element(By.XPATH, "//input[@id= 'alertbtn']").click()
time.sleep(1)
# this will accept it (press ok)
driver.switch_to.alert.accept()

time.sleep(1)

# if you want to print the popup
driver.find_element(By.XPATH, "//input[@id= 'name']").send_keys('Jan')
time.sleep(1)
driver.find_element(By.XPATH, "//input[@id= 'alertbtn']").click()
time.sleep(1)
alert = driver.switch_to.alert
print(alert.text)

# # now we see if it is printing correctly what we typed in the input
# # we use assert
# # assert works on True & False
# # if condition is True it wont show any error or output
# # if condition is False it will show assertion error
# i-e
# assert 2==3    <- this will show error when run
# assert 2!=3    <- this will exit code 0 when run
assert 'Jan' in alert.text

alert.accept()

# now when we have two options(buttons) in popup
# we use dismiss method
# accept is for positive option like OK etc
# dismiss is for negative option like Cancel etc
driver.find_element(By.XPATH, "//input[@id='name']").send_keys('Ali Jan')

time.sleep(1)

driver.find_element(By.XPATH, "//input[@id='confirmbtn']").click()

time.sleep(1)

driver.switch_to.alert.dismiss()