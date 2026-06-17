#单分支结构
a,b,c=1,3,4
if a+b>=c :
    print("ovo")
#若只有一个if块，没有elif和else则称为单分支结构

#双分支结构
num=float(input("enter a num"))
if num%2==0 :
    print("偶数")
else :
    print("奇数")


#多分支结构
'''
在一段多分支程序中
条件从上往下判断，判为False后直接进入下一个判断，判为True后直接执行执行体，
且执行完后不会进入下一个判断而是直接跳出整个分支结构
有了elif后可以不写else
即
if
elif
elif
'''
s=float(input("enter the stu's score"))
if s>=90 :
    print("S")
elif 80<=s<90:
    print("A")
elif 70<=s<80 :
    print("B")
elif 60<=s<70 :
    print("C")
else:
    print("D")
#这就是多分支结构

#if也可以进行嵌套使用
a,b,c=1,20,399
if a<10 :
    if a+b<c :
        print(111)
    elif a+b==c :
        print(222)
    elif a+b>c :
        print(123)
else :
    print(0)