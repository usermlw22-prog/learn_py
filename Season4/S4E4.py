#条件简写表达式

#从键盘录入两个数比较大小

num1=float(input("enter the first num"))
num2=float(input("enter the second num"))


'''常规方法
if num1>num2:
    print("num1 is bigger")
elif num1==num2 :
    print("they are equal")
else :
    print("num2 is bigger")
'''

#in order to simplify it, sth is introduced
a= "num1 is bigger" if num1>=num2 else "num2 is bigger"
#在这个简写的表达式中if xxxxx else若判断为True则执行if前的内容，若为False则执行else后的内容
print(a)