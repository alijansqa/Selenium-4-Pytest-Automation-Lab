# when you want to grab table content one by one you use this
# if you want to grab whole table then we use pandas

# install openpyxl through terminal
# pip install openpyxl

import openpyxl

# for already present file
wb = openpyxl.load_workbook('D:\\SQA\\ManualProjects\\Template.xlsx')
# if you want other sheets instead of 1st you mention other sheet name i-e
sheet = wb['TEST CASES']
# now if you want to call something specific
a = sheet['A1'].value
b = sheet.cell(1,1).value

print(a,b)