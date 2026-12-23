# Network tab calls

# inspect the webpage
# go to network tab
# there will be multiple request java etc when hit reload, click any name to see header, preview, etc


# below method only shows network logs in the output without request status

import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.set_capability("goog:loggingPrefs", {"performance": "ALL"})        # network requests
options.add_experimental_option('detach', True)

console_error_list = []
driver = webdriver.Chrome(options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(5)

logs = driver.get_log('performance')

for log in logs:
    print(log)