# driver.switch_to.window(driver.window_handles[x])

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


chrome_option = Options()
chrome_option.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= chrome_option)
driver.get("https://www.testmuai.com/selenium-playground/window-popup-modal-demo/")

driver.find_element(By.XPATH, "//a[@title= 'Follow Twitter & Facebook']").click()

# now when new window opens, it wont auto shift to new window url
# thats why we use switch here

print(driver.window_handles)  # to see the driver windows, it will show which window it is currently on in a list
# our site opens 2 windows so we have to shift to second window
# we will choose which window we want to shift
# now we shift driver window
driver.switch_to.window(driver.window_handles[1])
# now we enter new window xpath where want to click
driver.find_element(By.XPATH, "//div[@class='x1ja2u2z x78zum5 x2lah0s x1n2onr6 xl56j7k x6s0dn4 xozqiw3 x1q0g3np x14ldlfn x1b1wa69 xws8118 x5fzff1 x972fbf x10w94by x1qhh985 x14e42zd x9f619 xp48ta0 xtssl2i xv9rvxn x1fq8qgq']").click()


# if you want to jump back on main window [0], write that exact command
# driver.switch_to.window(driver.window_handles[0])