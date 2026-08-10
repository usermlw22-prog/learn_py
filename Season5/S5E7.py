#else
'''
else放在for和while循环之后
正常流程是执行完循环之后进入else代码块
但如果遇到break则不仅会结束循环还会跳过else直接执行后续内容
'''

#依旧密码输入问题，最多输入三次
#for循环版
psw=123
for i in range(1,4) :
    a=int(input("pls enter the psw :  "))
    if a==psw :
        print("successful")
        break
    else:
        print(f"password wrong, try again! {3-i} times left")

else :
    print("u are out of chance!!!")

#while循环版
psw=12
t=1
while t<4 :
    b=str(input("enter ur psw pls : "))
    if b==psw :
        print("successful")
        break
    else :
        if t!=3 :     
            print(f"psq wrong, {3-t} times left")
    t+=1
else :
    print("ur out of chance")