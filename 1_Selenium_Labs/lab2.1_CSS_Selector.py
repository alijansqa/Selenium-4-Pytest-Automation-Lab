# We use CSS Sellector and XPath where there is no ID,name,class etc or we can not use these
# because name,class etc they have common value in these
# we need to use unique attributes/values
# attribute -> value,name,class,id
# value -> actual value of id,name,class etc
# Syntax:
# CSS -> tagname[attribute= 'value']
# ID -> tagname#IDvalue
# Class -> tagname.classvalue

# now go to the website you want to test and inspect the element radio

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# to keep chrome window stay open
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.maximize_window()

# click something with css selector
driver.find_element(By.CSS_SELECTOR, "input[value='radio1']").click()

# to check inputs uniqueness, write in chrome console
# Syntax -> $("tagname[attribute='value']")
# write $("input[value='radio1']") then press enter
# expand the output, check the lenght if it is 1 that means it is unique and comes once

# Now we use Css Selector with ID & Class
# we write any text in input form
# tagnames are optional
# for Id -> syntax -> tagname#IDvalue
driver.find_element(By.CSS_SELECTOR, "#name").send_keys("Ali Jan")

# for Class -> syntax -> tagname.classvalue
driver.find_element(By.CSS_SELECTOR, ".inputs").send_keys("SQA")
# or
driver.find_element(By.CSS_SELECTOR, "input.inputs").send_keys("SW")
