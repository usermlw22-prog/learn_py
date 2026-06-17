#input函数那些事

a=input("who u are？   ")#input会把用户输入的值赋到a中
print(f"欢迎{a}",type(a))#不管用户输入什么都会被判定为str类型

#小练习 ：比较大小
b=input("enter the first num")
c=input("enter the second num")
if b>c :
    print("the first num is bigger")
if b<c :
    print("the second one is bigger")
else:
    print("they are same size")