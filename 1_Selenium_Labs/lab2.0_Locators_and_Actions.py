'''
Navigation:
drive.get("URL")

Locators:
Locators means which locates web elements (buttons, input, dropdown, checboxes)
includes id, name, link_text, class_name, xpath

Find_element_by_(id,name, link_text, class_name, xpath)

Actions:
Basic action commands

.send_keys = to enter input value in a blank
.click() = to give a click command
.clear() = to clear the input field
.text() = to copy the text

Now to launch a site in chrome
#
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://automationexercise.com")
driver.maximize_window()
print(driver.title)
print(driver.current_url)
input("Press enter to close the browser...")
driver.quit()

'''''
# Right click chrome window go to inspect then expand body and select the element you want html code for
# or right click the element to go its code
# we need html code to check the element
# inspect the data type and its value
# suppose if you want to test input value of name
# you find the element by id, name then send the values

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# choose one from id,name etc

# by id
driver.find_element(By.ID, "name").send_keys("Ali")

# by name
driver.find_element(By.NAME, "enter-name").send_keys("Jan")

# by class (not recommended class can be same for many. whichever class is first in html code, it will get it. key value should be unique
driver.find_element(By.CLASS_NAME, "inputs").send_keys("Ali Jan")

# to click
driver.find_element(By.ID, "alertbtn").click()

# handle pop up on page
driver.switch_to.alert.accept()

# for link_ text
# if tag name starts with a, it is link
driver.find_element(By.PARTIAL_LINK_TEXT, "I’ll help you prepare for your next QA job — Explore the QA Career Accelerator.").click()

# for .text
# white text has to be there fot it to work
# store it in variable
a = driver.find_element(By.ID, "openwindow").text
print(a)

input("Press enter to close the browser...")


