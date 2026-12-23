# for adding a cookie, it will be in dictionary
# driver.add_cookie({'name': 'foo', 'value': 'bar'})


import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://google.com")

driver.add_cookie({'name' : 'foo', 'value': 'bar'})

cookies = driver.get_cookies()
time.sleep(3)

for cookie in cookies:
    print(cookie)



