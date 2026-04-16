from openpyxl import load_workbook
from openpyxl.styles import PatternFill
import fnmatch

#入力ファイルと出力ファイルを指定
input_file='product_list.xlsx'
output_file='product_list_mark.xlsx'

#商品IDの条件（ワイルドカード）
find_pattern='KS*3'

#Excelファイルの読み込み
workbook=load_workbook(input_file)
sheet=workbook.active

#マーク用の赤色のスタイルを定義
red_fill=PatternFill(fgColor='ff0000',fill_type='solid')

#条件に合う行を探してマーク
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,min_col=1,max_col=4):
    product_id=row[0].value #商品ID（A列）を取得
    #ワイルドカードが一致するか確認
    if product_id and fnmatch.fnmatch(product_id,find_pattern):
        #1行すべてを赤色でマーク
        for cell in row:
            cell.fill=red_fill

#加工したExcelファイルを保存
workbook.save(output_file)
print(f'{output_file}に保存しました')