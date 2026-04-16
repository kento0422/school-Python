#データベースに接続し（存在しない場合は作成）、
#データベースにテーブルを作成する
import sqlite3

#カレントディレクトリにデータベースsample.dbを作成する
#すでに存在していれば、それに接続する
dbname='sample.db'
conn=sqlite3.connect(dbname)

#sqliteを操作するカーソルオブジェクトを作成
cur=conn.cursor()

#employeesというtableを作成する
#大文字部はSQL文、小文字でも問題ない
sql='''CREATE TABLE personel(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    height INTEGER NOT NULL,
    weight REAL NOT NULL)'''
cur.execute(sql)

#データベースへコミット、これで変更が反映される
conn.commit()

#データべースへのコネクションを閉じる（必須）
conn.close()