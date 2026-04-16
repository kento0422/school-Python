def is_leapyear(year):
    if year%400==0:
        print(f'西暦{year}年はうるう年です')
    elif year%4==0 and year%100>0:
        print(f'西暦{year}年はうるう年です')
    else:
        print(f'西暦{year}年はうるう年ではありません')
    
year=int(input('西暦を入力してください >>'))
is_leapyear(year)