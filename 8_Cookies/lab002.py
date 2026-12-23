import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://google.com")

cookies = driver.get_cookies()
time.sleep(3)

# for specific cookie value
cookievalue = driver.get_cookie('SEARCH_SAMESITE')['value']
print(cookievalue)

# for deleting a cookie
# driver.delete_cookie('name')

# for deleting all cookie
# driver.delete_all_cookies()



