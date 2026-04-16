#Excelファイルsales_data.xlsxから月々の売上を表示し、年間売上合計を計算する
import openpyxl

file='sales_data.xlsx'
book=openpyxl.load_workbook(file)
sheet=book['Sheet1']

sales_list=[]

#月々の売上データを読み取って表示する
for row in sheet.iter_rows(min_row=2,values_only=True): #値のみを取得
    month, sales=row
    print(f'{month}月：{sales:,}円')
    sales_list.append(sales)
    
#年間の売上合計を計算
total_sales=sum(sales_list)
print(f'\n年間の売上合計：{total_sales:,}円')