# Locate element with tagname 'input' then in send_keys, give the complete path of the file
# inspect upload button, find input, if upload button does not have input tagname check its child
# input tagname is compulsory


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get('https://the-internet.herokuapp.com/upload')

driver.find_element(By.XPATH, "//input[@id='file-upload']").send_keys("C:\\Users\\ali01\\Downloads\\SQA\\Notes\\Python Automation Blueprint.pdf")
driver.find_element(By.XPATH, "//input[@id= 'file-submit']").click()







