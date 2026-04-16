import math

def int_input():
    i=int(input('整数を入力してください >>'))
    return i

def int_max(int_list):
    print(f'最大値は{int(max(int_list))}です')

int_list=[]
count=0
while count<3:
    int_list.append(int_input())
    count+=1

int_max(int_list)