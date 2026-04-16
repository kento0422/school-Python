from openpyxl import Workbook

# 1. 新規Excelブックを作成
wb = Workbook()

# 2. アクティブなシートを取得
ws = wb.active

# セル「C3」に「Hello」と書き込む
ws["C3"] = "Hello"

# 3. ファイルとして保存
wb.save("excel_write_c3_hello.xlsx")

print("Excelファイルを作成しました。")