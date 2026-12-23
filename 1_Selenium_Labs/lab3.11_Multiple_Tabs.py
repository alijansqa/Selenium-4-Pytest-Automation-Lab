# driver.switch_to.window(driver.window_handles[x])


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

chrome_options= Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= chrome_options)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.find_element(By.XPATH, "//a[@id='opentab']").click()
# for clean script shift the driver tight after the command
tab = driver.window_handles[1]

# lets open a new window too
driver.find_element(By.XPATH, "//button[@id='openwindow']").click()
window2 = driver.window_handles[2]  # driver will be 2 here

print(driver.window_handles)

# now we can switch forth and back to whichever driver we want either tab or window

driver.switch_to.window(tab)
driver.find_element(By.XPATH, "//a[normalize-space()='cloudflare.com']").click()

driver.switch_to.window(window2)
driver.find_element(By.XPATH, "//a[normalize-space()='Error 526']").click()
