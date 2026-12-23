# fetching sheet output

import openpyxl

wk = openpyxl.load_workbook("../TestData/test_login.xlsx") # ../ means going folder back
sheet_names = wk.sheetnames
print(sheet_names)

sheet = wk["test_data"]  # test_data is 1st sheet name
resultant_list = list(sheet.values)
parameterize_list = list(sheet.values)[1:] # this will remove coloumn name
print(resultant_list)
print(parameterize_list)

