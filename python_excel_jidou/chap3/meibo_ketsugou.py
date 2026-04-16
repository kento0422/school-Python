import os
from openpyxl import load_workbook,Workbook

#ファイルを指定
input_folder='meibo'
output_file='meibo_ketsugou.xlsx'

#出力用のブックを作成
output_book=Workbook()
output_sheet=output_book.active

#ヘッダ行を追加
output_sheet.append(['部署名','顧客名','担当者','電話番号','特記事項'])

#meiboフォルダのExcelファイルを列挙して結合
for filename in os.listdir(input_folder):
    if not filename.endswith('.xlsx'): #Excelファイル以外は処理しない
        continue
    #ファイル名から拡張子を除いた部分を部署名とする
    department_name=filename[:-5] #ファイル名の最後の5文字「.xlsx」を除く
    file_path=os.path.join(input_folder,filename)
    #Excelファイルを読み込む
    workbook=load_workbook(file_path)
    sheet=workbook.active
    #名簿を読み込んで結合（ヘッダを除くため2行目から）
    for row in sheet.iter_rows(min_row=2,values_only=True):
        #部署名を追加してリストを結合して行を作る
        output_sheet.append([department_name]+list(row))
#結合済みの名簿を保存
output_book.save(output_file)
print(f'名簿を結合しました：{output_file}')