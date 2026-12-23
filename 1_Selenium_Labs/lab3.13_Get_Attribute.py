# driver.find_element(By.XPATH, "").get_attribute("attribute name")

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v153.dom import get_attributes

c_o = Options()
c_o.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= c_o)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

a = driver.find_element(By.XPATH, "//input[@id= 'name']").get_attribute("placeholder")
print(a)

# now if we input any value and want to get that exact text
driver.find_element(By.XPATH, "//input[@id= 'name']").send_keys("ALI JAN")
b = driver.find_element(By.XPATH, "//input[@id= 'name']").get_attribute("value")
print(b)


# if we want to get text which already there in html code in white color
c = driver.find_element(By.XPATH, "//legend[normalize-space()='Switch Window Example']").text
print(c)