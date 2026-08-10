#continue语句
#continue语句是用来跳出当前循环的，即直接进入循环中的下一次条件判断,与if搭配使用
for _ in range(3):
    if _%2==1 :
        continue
    print(_)

#输出1到50之间所有5的倍数
for a in range(1,51) :
    if a%5==0 :
        print(a)

for i in range(1,51) :
    if i%5 != 0 :
        continue
    print(i)