from openpyxl import load_workbook
from openpyxl.styles import numbers

#Excelファイルを読み込む
wb=load_workbook('gdp_list.xlsx')
ws=wb.active

#各行のB列（GDP）とC列（人口）の合計・平均・最大値を取得する
gdp_list=[]
pop_list=[]

#2行目から22行目まで読み取り（ヘッダ除外）
for row in ws.iter_rows(min_row=2,max_row=22,min_col=2,max_col=3):
    gdp=row[0].value
    pop=row[1].value
    if isinstance(gdp,(int,float))and isinstance(pop,(int,float)):
        gdp_list.append(gdp)
        pop_list.append(pop)

#集計関数
def calc_stats(values):
    return{
        '合計':sum(values),
        '平均':sum(values)/len(values) if values else 0,
        '最大':max(values) if values else 0
    }

gdp_stats=calc_stats(gdp_list)
pop_stats=calc_stats(pop_list)

#23行目以降に入力
max_row=ws.max_row
start_row=max_row+1
ws[f'a{start_row}']='項目'
ws[f'b{start_row}']='GDP'
ws[f'c{start_row}']='人口'

for i, label in enumerate(['合計','平均','最大']):
    r=start_row+i+1
    ws[f'a{r}']=label
    ws[f'b{r}']=gdp_stats[label]
    ws[f'a{r}']=pop_stats[label]
    #数値のフォーマットをカンマ区切りに設定
    ws[f'b{r}'].number_format=numbers.FORMAT_NUMBER_COMMA_SEPARATED1
    ws[f'c{r}'].number_format=numbers.FORMAT_NUMBER_COMMA_SEPARATED1

#結果を新しいファイルに保存
wb.save('gdp_list_summary.xlsx')
print('保存完了：gdp_list_summary.xlsx')