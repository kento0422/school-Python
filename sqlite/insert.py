#テーブルにデータを挿入する
import sqlite3

dbname='sample.db'
conn=sqlite3.connect(dbname)
cur=conn.cursor()

#大文字はSQL文、小文字でも問題ない
sql='''INSERT INTO personnel VALUES(NULL, "田中太郎", 173, 62.5)'''
cur.execute(sql) #SQL文を実行する
print(f'personenlテーブルに{cur.rowcount}件のデータを追加しました')

sql='''INSERT INTO personnel VALUES(NULL, "鈴木花子", 157, 53.1)'''
cur.execute(sql) #SQL文を実行する
print(f'personenlテーブルに{cur.rowcount}件のデータを追加しました')

sql='''INSERT INTO personnel VALUES(NULL, "佐藤次郎", 180, 75.8)'''
cur.execute(sql) #SQL文を実行する
print(f'personenlテーブルに{cur.rowcount}件のデータを追加しました')

#データベースへコミット、これで変更が反映される
conn.commit

conn.commit
