#run below command in pycharm terminal to install seleium first

#pip install selenium

# then install webdriver

from selenium import webdriver   # mandatory

# initiaize chrome browser session ( selenium manager handles the driver automatically)
driver = webdriver.Chrome()     # mandatory

# maximize the window
driver.maximize_window()

# navigate to google
driver.get("https://google.com")    # mandatory

# print page title to verify execution
print('Webdriver is installed successfully')

# clean teardown
driver.quit()