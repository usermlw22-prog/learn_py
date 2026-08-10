#break
#break会打破整个循环,常与if搭配使用
for a in range(10):
    print(a)
    break

i=1
while i in range(10):
    if i%2==0 :
        print(111)
        break
    i+=1
print(i)

#输入密码
password,b=123,3
for i in range(3):
    a=int(input("enter the psw"))
    if a==password :
        print("lets go")
    elif i==0 and a!=password :
        print("wrong pls try again")
        b-=1
    else:
        b-=1
        if b!=0 :
            print(f"wrong again, u have {b} times left!")
        else :
            print("wrong! u are out of chance!!!")
    i+=1