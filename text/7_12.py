import matplotlib.pyplot as plt

#体重データ
weight=[68.4,68.0,69.5,68.4,68.6,70.2,71.4,70.8,68.5,68.6,68.3,68.4]

#横軸の設定
x=list(range(1,len(weight)+1))

#折れ線グラフの作成
plt.plot(weight)

#グラフの表示
plt.show()
