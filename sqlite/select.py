#テーブルからデータを検索する
import sqlite3

dbname='sample.db'
conn=sqlite3.connect(dbname)
cur=conn.cursor()

#大文字部分はSQL文、小文字でも問題ない
data=cur.execute('SELECT * FROM personnel')

#fetchall()を使って中身を全て取得し、表示する
#fetchall()はリストを返す
for row in data.fetchall():
    print(row)
#cur.fetchall()でもよい
#for row in cur.fetchall()
#print(row)


