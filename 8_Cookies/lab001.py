# A cookie is a message given  to the web browser by a web server. This lets browser store info login, username, carts etc
# inspect webpage, go to application tab, chech cookies in storage.
# there will be cookie name, value, domain etc
# result comes in dictionary

import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://google.com")

# for all coookies
cookies = driver.get_cookies()
time.sleep(3)

for cookie in cookies:
    print(cookie)

# for specific cookie name
cookiename = driver.get_cookie('SEARCH_SAMESITE')
print(cookiename)