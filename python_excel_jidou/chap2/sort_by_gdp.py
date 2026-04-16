from openpyxl import load_workbook

# 1. Excelファイルを読む
input_file = "gdp_list.xlsx"
output_file = "gdp_list_sort_by_gdp.xlsx"

wb = load_workbook(input_file)
ws = wb.active

# 2. データ取得（ヘッダ除く）
data = list(ws.iter_rows(min_row=2,values_only=True))

# B列（インデックス1）で降順ソート
sorted_rows = sorted(data, key=lambda x: x[1], reverse=True)

# 3. 元のシートに上書き
# ソート済みデータを書き込み
for row_idx,row_data in enumerate(sorted_rows,start=2):
    for col_idx,value in enumerate(row_data,start=1):
        ws.cell(row=row_idx,column=col_idx,value=value)

# 4. 保存
wb.save(output_file)

print("ソート完了:", output_file)