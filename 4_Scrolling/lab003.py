# Scroll to specific element X
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

c_o = Options()
c_o.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= c_o)

driver.get("https://mdbootstrap.com/docs/standard/methods/lazy-loading")


section = driver.find_element(By.XPATH, "//section[@id='section-offset']")
driver.execute_script("arguments[0].scrollIntoView();", section)

driver.implicitly_wait(30)

img_url = driver.find_element(By.XPATH, "//section[@id='section-offset']//img[@alt='Small Apartment']").get_attribute("src")
print(img_url)