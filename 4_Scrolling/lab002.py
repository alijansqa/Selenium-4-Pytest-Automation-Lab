# Scroll to last page

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://mdbootstrap.com/docs/standard/methods/lazy-loading")

driver.implicitly_wait(10)

# either enter last page pixel below in X or use the proper one line script
# driver.execute_script("window.scrollTo(0, X)")


driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

# if you want to go up
driver.execute_script("window.scrollTo(0, 0)")

img_url = driver.find_element(By.XPATH, "(//img[@alt= 'Small Apartment'])[1]").get_attribute("src")
print(img_url)
