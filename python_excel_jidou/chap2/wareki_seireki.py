from openpyxl import Workbook

# 1. 新規Excelブックを作成してアクティブなシートを取得
wb = Workbook()
ws = wb.active

# 2. ヘッダ行を設定
ws["A1"] = "西暦"
ws["B1"] = "和暦"

# 和暦の元号定義（開始年）
eras = [
    ("昭和", 1926),
    ("平成", 1989),
    ("令和", 2019)
]

# 和暦変換関数
def convert_to_wareki(year):
    for name, start in reversed(eras):
        if year >= start:
            wareki_year = year - start + 1
            if wareki_year == 1:
                return f"{name}元年"
            else:
                return f"{name}{wareki_year}年"

# 3. データ作成（1940年から100年分）
start_year = 1940

for i in range(100):
    seireki = start_year + i
    wareki = convert_to_wareki(seireki)

    ws.cell(row=i+2, column=1, value=seireki)
    ws.cell(row=i+2, column=2, value=wareki)

# 4. ファイル保存
wb.save("wareki_seireki.xlsx")

print("Excelファイルを作成しました。")