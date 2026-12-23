import openpyxl

# for creating new file
wb = openpyxl.Workbook()
sheet = wb.active   # wb.active will activate 1st sheet of the file
sheet.title = 'DEMO SHEET'

sheet.cell(1,1).value = 'TEST CASES'
wb.save('D:\\SQA\\PythonProjects\\Selenium_Automation\\Sheets\\demo1.xlsx')
