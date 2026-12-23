# static droopdown is which shows all options right below when you click it
# it's tagname should be select, or else we will have to use another method
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select

chrome_option = Options()
chrome_option.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_option)

driver.get('https://rahulshettyacademy.com/AutomationPractice/')
static_dropdown = Select(driver.find_element(By.XPATH,"//select[@id='dropdown-class-example']"))
static_dropdown.select_by_visible_text('Option3')
# to make the speed slow, debug it or use time.sleep()
time.sleep(2)
static_dropdown.select_by_index(1)
time.sleep(2)
static_dropdown.select_by_value('option2') # this value means attributes value