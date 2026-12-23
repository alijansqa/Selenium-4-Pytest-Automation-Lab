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
numbers_of_rows = driver.find_elements(By.XPATH, "//div[@class='tableFixHead']//tbody/tr")

i = 1
for item in numbers_of_rows:
    sheet.cell(i, 1).value = driver.find_element(By.XPATH, "//div[@class='tableFixHead']//tbody/tr["+str(i)+"]/td[1]").text
    sheet.cell(i, 2).value = driver.find_element(By.XPATH, "//div[@class='tableFixHead']//tbody/tr["+str(i)+"]/td[2]").text
    sheet.cell(i, 3).value = driver.find_element(By.XPATH, "//div[@class='tableFixHead']//tbody/tr["+str(i)+"]/td[3]").text
    sheet.cell(i, 4).value = driver.find_element(By.XPATH, "//div[@class='tableFixHead']//tbody/tr["+str(i)+"]/td[4]").text

    i = i + 1


wb.save('D:\\SQA\\PythonProjects\\Selenium_Automation\\Sheets//demo1.xlsx')