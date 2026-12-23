from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import ActionChains


chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get('https://the-internet.herokuapp.com/context_menu')

action = ActionChains(driver)
# context_click means right click
action.context_click(driver.find_element(By.XPATH, "//div[@id = 'hot-spot']")).perform()

# for double click
action.double_click(driver.find_element(By.XPATH, "//div[@id = 'hot-spot']")).perform()



