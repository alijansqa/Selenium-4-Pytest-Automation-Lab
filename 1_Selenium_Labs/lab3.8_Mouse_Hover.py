# import ActionChains
# some sites have the option for hover the mouse on an element to make its options visible


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import ActionChains

chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

action = ActionChains(driver)   # when we use action, we have to put 'perform()' in the end
action.move_to_element(driver.find_element(By.XPATH, "//button[@id= 'mousehover']")).perform()
action.move_to_element(driver.find_element(By.XPATH, "//a[normalize-space()='Top']")).click().perform()