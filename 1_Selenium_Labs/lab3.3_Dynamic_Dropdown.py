# in dynamic dropdown, there are no options when clicked on the box
# they appear when we start typing
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

chrome_option = Options()
chrome_option.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_option)

driver.get('https://www.cleartrip.com/do/search/flights')

# inspect the dropdown first
# type something in the dropdown then inspect the suggestion you want
driver.find_element(By.NAME, "from").send_keys('del')
time.sleep(1)


# we will use parent to child here
# this xpath will keep changing that is why it is dynamic

from_airport = driver.find_elements(By.XPATH, "//ul[@id='ui-id-1']/li/div")

for airport in from_airport:
    print(airport.text)

    if airport.text == "Adelaide, AU - Adelaide (ADL)":
        airport.click()
        break

driver.find_element(By.NAME, "to").send_keys('york')
time.sleep(1)

to_airport = driver.find_elements(By.XPATH,"//ul[@id='ui-id-2']/li/div")

for final_airport in to_airport:
    print(final_airport.text)

    if final_airport.text == 'New York, US - John F Kennedy (JFK)':
        final_airport.click()
    else:
        pass