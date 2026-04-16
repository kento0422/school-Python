from openpyxl import load_workbook
from openpyxl.styles import numbers

#Excelファイルを読み込む
wb=load_workbook('gdp_list.xlsx')
ws=wb.active

#23行目以降に出力
max_row=ws.max_row
start_row=max_row+1
ws[f'a{start_row}']='項目'
ws[f'a{start_row}']='GDP'
ws[f'a{start_row}']='人口'

ws[f'a{start_row+1}']='合計'
ws[f'a{start_row+2}']='平均'
ws[f'a{start_row+3}']='最大'

ws[f'b{start_row+1}']=f'=sum(b2:b{max_row})'
ws[f'b{start_row+2}']=f'=average(b2:b{max_row})'
ws[f'b{start_row+3}']=f'=max(b2:b{max_row})'

ws[f'c{start_row+1}']=f'=sum(b2:b{max_row})'
ws[f'c{start_row+2}']=f'=average(b2:b{max_row})'
ws[f'c{start_row+3}']=f'=max(b2:b{max_row})'

#セルの書式を「カンマ区切りの数値（少数なし）」に設定
comma_format='#,##0'
for row in range(start_row,start_row+3):
    ws[f'b{row}'].number_format=comma_format
    ws[f'c{row}'].number_format=comma_format

#結果を新しいファイルに保存
wb.save('gdp_list_summary2.xlsx')
print('保存完了：gdp_list_summary2.xlsx')