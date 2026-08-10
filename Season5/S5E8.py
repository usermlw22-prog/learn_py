#嵌套循环

#输出一个九九乘法表

for i in range(1,10) :
    for a in range(1,i+1) :
        print(i,"*",a,"=",i*a,end="    ")
    print()#这里的print()起到一个提示换行的作用