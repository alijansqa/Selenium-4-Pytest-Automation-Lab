# for better visiblity and status codes
# for inspecting responses in debug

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

responses = []
for entry in driver.get_log("performance"):
    msg = json.loads(entry["message"])["message"]
    if msg.get("method") == "Network.responseReceived":
        r = msg["params"]["response"]
        responses.append({
            "status": r.get("status"),
            "url": r.get("url"),
            "headers": r.get("headers")
        })

# put a breakline on the next line to inspect responses in pycharm debugger
failed = [item for item in responses if (item["status"] or 0) >= 400]
print(failed)