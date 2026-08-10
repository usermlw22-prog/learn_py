#while循环
#while后面接条件判断，若成立则执行循环体，执行完毕再进行判断，直到判断为False
a=0
if a<10 :
    print(a)
    a+=1

while a<10 :
    print(a)
    a+=1

'''while和if的区别
if在判断为True后执行完执行体后会进入后续的代码
while在判断为true后执行完执行体之后还会重新进行条件判断直到判断为false再继续走
见附件
'''

#计算0到100的偶数之和
count=0
a=0
while a in range(101) :
    if a%2==0 :
        count+=a
    a+=1
print(count)

count=0
a=0
while a < 101 :
    count+=a
    if a%2==1 :
        count-=a
    a+=1
print(count)