# For scrolling step-wise

import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

c_o = Options()
c_o.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= c_o)

driver.get("https://mdbootstrap.com/docs/standard/methods/lazy-loading")


section = driver.find_element(By.XPATH, "//section[@id='section-offset']")

y = 1000
for step in range(0, 5):
    driver.execute_script("window.scrollTo(0, "+str(y)+")")
    y += 1000
    time.sleep(1)

img_url = driver.find_element(By.XPATH, "//section[@id='section-offset']//img[@alt='Small Apartment']").get_attribute("src")
print(img_url)