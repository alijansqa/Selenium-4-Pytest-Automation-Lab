import openpyxl

FILE_PATH = r"D:\SQA\PythonProjects\Selenium_Automation\TestData\test_login.xlsx"
workbook = openpyxl.load_workbook(FILE_PATH)


class BaseData:
    def __init__(self, sheet_name):
        self.sheet = workbook[sheet_name]


class ExcelMethods(BaseData):

    def get_parametrize_list(self):
        self.del_existing_result_column()
        parametrize_list = list(self.sheet.values)[1:]
        print(parametrize_list)
        return parametrize_list

    def update_result_in_excel(self, s_no, status):
        row_number = 0
        self.create_result_column()
        column_number = self.get_result_column_number()

        for col in self.sheet.iter_cols(values_only=True, max_col=1):
            for cell in col:
                row_number = row_number + 1
                if cell == s_no:
                    break

        if status:
            status = "Pass"
        else:
            status = "Fail"

        self.sheet.cell(row_number, column_number).value = status
        workbook.save(FILE_PATH)

    def get_result_column_number(self):
        list_with_values = [cell.value for cell in self.sheet[1]]
        column_number = list_with_values.index("Test Result") + 1
        return column_number

    def create_result_column(self):
        list_with_values = [cell.value for cell in self.sheet[1]]
        if "Test Result" in list_with_values:
            pass
        else:
            self.sheet.cell(1, self.sheet.max_column + 1).value = "Test Result"

    def del_existing_result_column(self):
        list_with_values = [cell.value for cell in self.sheet[1]]
        if "Test Result" in list_with_values:
            self.sheet.delete_cols(self.sheet.max_column)
            workbook.save(FILE_PATH)