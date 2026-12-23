# for better visiblity and status codes

import json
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


for entry in driver.get_log("performance"):
    msg = json.loads(entry["message"])["message"]
    if msg.get("method") == "Network.responseReceived":
        r = msg["params"]["response"]
        print(r.get("status"), r.get("url"))


    # if r["status"] >= 400:    # for specific code
            # print(r.get["status"], r.get["url"])