# inspect the webpage
# go to console tab
# there will be website logs
# there will be red logs which are failed logs
# yellow logs are warning logs
# for developers mainly but testors can get tasks to print or see if failed logs come then TC will fail, if not they pass
# to get these logs:
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
options.add_experimental_option('detach', True)

console_error_list = []
driver = webdriver.Chrome(options)
driver.get("https://www.tutorialspoint.com/article/getting-console-log-output-from-chrome-with-selenium-python-api-bindings")
time.sleep(5)

logs = driver.get_log('browser')
# print(logs)       # for printing logs

# for better visibility:

# for log in logs:
#     print(log)


# basically log is a dictionary
# severe logs are to be reported


# now you can debug it and see the log count and everything and whatever level you want

for log in logs:
    if log["level"] == "SEVERE":
        console_error_list.append(log["message"])

print(console_error_list)





