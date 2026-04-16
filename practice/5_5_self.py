#計算データの入力
def int_input():
    amount=int(input('支払総額を入力してください >>'))
    people=int(input('参加人数を入力してください >>'))
    return [int(amount),int(people)]

#割り勘の計算
def calc_payment(amount,people=2):
    dnum=amount/people #総額を人数で割る（端数も保持）
    pay=dnum//100*100 #100円未満も切り捨てる
    if dnum>pay: #元の値と比較して
        pay=int(pay+100) #小さければ100円未満があったので上乗せ
    payorg=amount-pay*(people-1) #幹事の支払額の計算
    return [int(pay),int(payorg)]

#結果の表示
def show_payment(pay,payorg,people=2): 
    print('***支払額***')
    print(f'1人あたり{pay}円({people}人)、幹事は{payorg}円です')

[amount,people]=int_input()
[pay,payorg]=calc_payment(amount,people)
show_payment(pay,payorg,people)
