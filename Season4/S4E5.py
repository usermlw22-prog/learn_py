#pass语句
#pass只是个占位符，在你不知道分支结构该怎么写的时候使用pass，
#不加pass程序会报错，加了可以继续测试其他代码
a=1
while a in range(1,4) :
    pass
    a+=1
print(111)

b=2
if a>b :
    pass
else:
    pass
