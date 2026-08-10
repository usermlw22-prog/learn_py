#for in循环
#for循环就是把可迭代对象（序列中，序列包括字符串，元祖，列表等）的元素挨个赋值给变量并依次进入执行体

for i in "gzzdaobo" :
    print(i)

for i in range(5) :#range()产生一个整数序列，也是个可迭代对象
    print(i)

for _ in range(4) :#如果只是想借range()使用一个循环次数,则可以用"_"做占位
    print(111)

#用for循环计算1到100的偶数和
count=0
for a in range (1,101):
    if a%2==0 :
        count+=a
print(count)

#找出100-999之间的水仙花数
for a in range(100,1000) :
    if (a//100)**3+((a%100)//10)**3+(a%10)**3==a :
        print(a)