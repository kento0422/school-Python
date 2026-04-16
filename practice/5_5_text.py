def int_input(msg):
    return int(input(f'{msg}を入力してください >>'))

def calc_payment(amount,people=2):
    dnum=amount/people #総額を人数で割る（端数も保持）
    pay=dnum//100*100 #100円未満も切り捨てる
    if dnum>pay: #元の値と比較して
        pay=int(pay+100) #小さければ100円未満があったので上乗せ
    payorg=amount-pay*(people-1) 
    return [int(pay),int(payorg)]

def show_payment(pay,payorg,people=2): 
    print('***支払額***')
    print(f'1人あたり{pay}円({people}人)、幹事は{payorg}円です')

#計算データの入力
amount=int_input('支払総額')
people=int_input('参加人数')
#割り勘の計算
[pay,payorg]=calc_payment(amount,people)
#結果の表示
show_payment(pay,payorg,people)
