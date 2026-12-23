# for making the xpaths dynamic

import openpyxl
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

c_o = Options()
c_o.add_experimental_option('detach', True)

driver = webdriver.Chrome(options= c_o)

driver.get('https://rahulshettyacademy.com/AutomationPractice/')
driver.implicitly_wait(15)

wb = openpyxl.Workbook()   # for creating new
sheet = wb.active
sheet.title = 'Table'

# for specific row & coloumn
# sheet.cell(1, 1).value = driver.find_element(By.XPATH, "//td[normalize-space()='Alex']").text

# for fetching all the rows & coloumns

# for skipping a child we use // double slash in xpath
rows = driver.find_elements(By.XPATH, "//div[@class='tableFixHead']//tbody/tr")
coloumns = driver.find_elements(By.XPATH, "//body//div//div//div//th")

j = 1
for item1 in rows:
    i = 1
    for item2 in coloumns:
        sheet.cell(j, i).value = driver.find_element(By.XPATH, "//div[@class='tableFixHead']/table/tbody/tr["+str(j)+"]/td["+str(i)+"]").text
        i = i + 1
    j = j + 1


wb.save('D:\\SQA\\PythonProjects\\Selenium_Automation\\Sheets//demo1.xlsx')