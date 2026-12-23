# Scrolling
# When we need scrolling to see something on the page


# driver.execute_script("window.scrollTo(0, X)")  => X is the vertical height measured in pixels. 0 is width here.
# driver.execute_script("window.scrollTo(0, document.body.scrollHeight)") => scroll to the last page
# driver.execute_script("arguments[0].scrollIntoView();", X) =>scroll to specific element X

# y = 1000
#   for step in range(0, 50):
#         driver.execute_script("window.scrollTo(0, "+str(y)+")")
#         y += 1000
#         time.sleep(1)

# some pages have lazy loading means if we do not scroll it wont load even if i run below code it will not work, until and unless i use scrolling
'''from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(s)

driver.get("https://mdbootstrap.com/docs/standard/methods/lazy-loading")
driver.maximize_window()
driver.implicitly_wait(10)


img_url = driver.find_element(By.XPATH, "(//img[@alt = 'Small Apartment'])[3]").get.attribute('src')
print(img_url)
'''''


# we will use scrolling now

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://mdbootstrap.com/docs/standard/methods/lazy-loading")

driver.implicitly_wait(10)

driver.execute_script("window.scrollTo(0, 2900)")

img_url = driver.find_element(By.XPATH, "(//img[@alt= 'Small Apartment'])[1]").get_attribute("src")
print(img_url)
