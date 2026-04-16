#ファイルsales_data.xlsxから7月の売上額（セルB8）を読み取る
import openpyxl

excel_file='sales_data.xlsx'
workbook=openpyxl.load_workbook(excel_file)
sheet=workbook['Sheet1']
cell_value=sheet['b8'].value
print(cell_value)
