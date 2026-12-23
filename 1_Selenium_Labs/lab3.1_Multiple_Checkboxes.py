# Create one XPATH which will be common for all checkboxes then use for loop to click all
# round shape means we can only select one
# square shape means multiple choices can be selected

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_option = Options()
chrome_option.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_option)

driver.get('https://rahulshettyacademy.com/AutomationPractice/')

# more than one check box so we will use find_elements and store it in a variable
# when we use mutliple checkboxes we use loop, we use a common element between all the checkboxes, not unique
checkboxes = driver.find_elements(By.XPATH, "//input[@type= 'checkbox']")
for checkbox in checkboxes:
    # if you want specific boxes you can use if else, if don't just use 'checkbox.click()' here
    if checkbox == checkboxes[1]:
        pass
    else:
        checkbox.click()
print(len(checkboxes))



