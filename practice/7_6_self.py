import random as r
answer=[]
prediction=[]

def int_gen():
    print('数当てゲームを始めます。3桁の数字を当ててください！')
    i=0
    for i in range(3):
        answer.append(int(r.randint(0,9)))
        prediction.append(int(input(f'{i+1}桁目の予想を入力 >>')))
        i+=1
    return (answer,prediction)

def game():
    hit,ball,n=0,0,0
    for n in range(3):
        if prediction[n]==answer[n]:
            hit+=1
        if prediction[n] in answer:
            ball+=1
        n+=1
    
    print(f'{hit}ヒット！{ball}ボール！')
    if hit==3:
        print('正解です！')
        return True
    else:
        return False

while True:
    int_gen()
    if game()==True:
        break
    else:
        if int(input('続けますか？ 1：続ける 2：終了 >>'))==1:
            continue
        else:
            break