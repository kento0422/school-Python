#ひな形「見積よひな形.xlsx」を元にして見積書「鈴木様見積書.xlsx」を作成する
from openpyxl import load_workbook
from datetime import datetime

temple_path='見積書ひな形.xlsx'
output_path='鈴木様見積書.xlsx'

#入力データ
customer_name='鈴木太郎'
current_data=datetime.now().strftime('%Y-%m-%d')
title='電話でのご注文'
detail=[
    {'code':1055,'name':'SDカード','q':3,'price':3500},
    {'code':2015,'name':'高性能マウス','q':1,'price':5200},
    {'code':3512,'name':'光るキーボード','q':1,'price':3800},
]

#ひな形を読み込む
wb=load_workbook(temple_path)
ws=wb.active

#入力データを書き込む
ws['g3']=current_data #日付
ws['b4']=customer_name #顧客名
ws['c10']=title #見積書のタイトル

#内訳を書き込む
start_row=15
for i,item in enumerate(detail):
    row=start_row+i
    ws[f'b{row}']=item['code'] #コード
    ws[f'c{row}']=item['name'] #商品名
    ws[f'e{row}']=item['q'] #個数
    ws[f'f{row}']=item['price'] #単価

#保存
wb.save(output_path)
print(f'見積書を作成しました：{output_path}')