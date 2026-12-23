# to update a cookie
# we can not update directly first we have to delete it

import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://google.com")

driver.delete_cookie('foo')
driver.add_cookie({'domain': 'www.google.com', 'httpOnly': False, 'name': 'foo', 'path': '/', 'sameSite': 'Lax', 'secure': True, 'value': '00000'})


cookies = driver.get_cookies()
time.sleep(3)

for cookie in cookies:
    print(cookie)