file1=open('sample.txt','r')
file2=open('copy.txt','w')
for line in file1:
    file2.write(line) #考え方は合ってたけど、答え見ちゃった
file1.close()
file2.close()